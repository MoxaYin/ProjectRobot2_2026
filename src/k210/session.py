"""Bounded local face-enrolment logic and temporary hash status.

This module contains no camera or model dependency. A vendor face backend
provides an embedding and face crop. The session keeps only normalised
embeddings in RAM and discards the crop after processing.
"""
import hashlib
import math
from dataclasses import dataclass
from enum import Enum

from common.protocol import Frame, MessageType


class DecisionType(Enum):
    MATCH = "match"
    NO_MATCH = "no_match"


@dataclass(frozen=True)
class FaceObservation:
    embedding: tuple[float, ...]
    crop_bytes: bytes
    quality: float


@dataclass(frozen=True)
class Decision:
    kind: DecisionType
    slot: int | None = None
    score: float = 0.0

    def as_frame(self):
        if self.kind is DecisionType.MATCH:
            return Frame(MessageType.MATCH, self.slot + 1)
        return Frame(MessageType.NO_MATCH, 0)


class SessionError(ValueError):
    pass


def _unit(vector):
    values = tuple(float(v) for v in vector)
    if not values:
        raise SessionError("embedding must not be empty")
    magnitude = math.sqrt(sum(v * v for v in values))
    if not math.isfinite(magnitude) or magnitude == 0:
        raise SessionError("embedding must have a finite non-zero length")
    return tuple(v / magnitude for v in values)


def _dot(left, right):
    if len(left) != len(right):
        raise SessionError("embedding dimensions do not match")
    return sum(a * b for a, b in zip(left, right))


class FaceSession:
    def __init__(self, max_slots=3, min_quality=0.60, match_threshold=0.86, min_gap=0.04):
        self.max_slots = int(max_slots)
        self.min_quality = float(min_quality)
        self.match_threshold = float(match_threshold)
        self.min_gap = float(min_gap)
        if self.max_slots < 1 or self.max_slots > 3:
            raise SessionError("max_slots must be between 1 and 3")
        self._templates = []

    @property
    def enrolled_count(self):
        return len(self._templates)

    def clear(self):
        self._templates.clear()
        return Frame(MessageType.CLEAR, 0)

    def enrol(self, observation):
        if observation.quality < self.min_quality:
            raise SessionError("face observation is below the quality threshold")
        if len(self._templates) >= self.max_slots:
            raise SessionError("all session slots are already occupied")
        embedding = _unit(observation.embedding)
        if self._templates:
            duplicate = max(_dot(embedding, item) for item in self._templates)
            if duplicate >= 0.96:
                raise SessionError("this face is already enrolled")
        slot = len(self._templates)
        self._templates.append(embedding)
        return Frame(MessageType.ENROLL, slot + 1)

    def recognise(self, observation):
        if observation.quality < self.min_quality or not self._templates:
            return Decision(DecisionType.NO_MATCH)
        embedding = _unit(observation.embedding)
        scores = sorted((_dot(embedding, item) for item in self._templates), reverse=True)
        best = scores[0]
        gap = best - scores[1] if len(scores) > 1 else 1.0
        if best < self.match_threshold or gap < self.min_gap:
            return Decision(DecisionType.NO_MATCH, score=best)
        slot = max(
            range(self.enrolled_count),
            key=lambda index: _dot(embedding, self._templates[index]),
        )
        return Decision(DecisionType.MATCH, slot=slot, score=best)

    def hash_accepted_crop(self, crop_bytes):
        if not crop_bytes:
            raise SessionError("accepted face crop is empty")
        digest = hashlib.sha256(crop_bytes).digest()
        if len(digest) != 32:
            raise SessionError("SHA-256 returned an invalid digest length")
        return digest

    def hash_status_frame(self, crop_bytes, slot):
        if slot < 1 or slot > self.enrolled_count:
            raise SessionError("hash slot is outside the current session")
        self.hash_accepted_crop(crop_bytes)
        return Frame(MessageType.HASH_OK, slot)
