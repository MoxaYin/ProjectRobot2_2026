import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from common.protocol import MessageType
from k210.session import DecisionType, FaceObservation, FaceSession, SessionError


def obs(values, crop=b"crop", quality=0.95):
    return FaceObservation(tuple(values), crop, quality)


class FaceSessionTests(unittest.TestCase):
    def setUp(self):
        self.session = FaceSession(match_threshold=0.80, min_gap=0.10)
        self.people = [
            obs((1, 0, 0), b"one"),
            obs((0, 1, 0), b"two"),
            obs((0, 0, 1), b"three"),
        ]

    def test_enrols_no_more_than_three_slots(self):
        self.assertEqual(self.session.enrol(self.people[0]).value, 1)
        self.assertEqual(self.session.enrol(self.people[1]).value, 2)
        self.assertEqual(self.session.enrol(self.people[2]).value, 3)
        with self.assertRaises(SessionError):
            self.session.enrol(obs((-1, 0, 0)))

    def test_recognises_enrolled_face(self):
        for person in self.people:
            self.session.enrol(person)
        decision = self.session.recognise(obs((0.05, 0.99, 0.02)))
        self.assertEqual(decision.kind, DecisionType.MATCH)
        self.assertEqual(decision.slot, 1)
        self.assertEqual(decision.as_frame().message_type, MessageType.MATCH)

    def test_unknown_face_returns_no_match(self):
        self.session.enrol(self.people[0])
        decision = self.session.recognise(obs((0.7, 0.7, 0)))
        self.assertEqual(decision.kind, DecisionType.NO_MATCH)
        self.assertEqual(decision.as_frame().message_type, MessageType.NO_MATCH)

    def test_low_quality_is_rejected_and_not_matched(self):
        with self.assertRaises(SessionError):
            self.session.enrol(obs((1, 0, 0), quality=0.4))
        self.session.enrol(self.people[0])
        self.assertEqual(
            self.session.recognise(obs((1, 0, 0), quality=0.4)).kind,
            DecisionType.NO_MATCH,
        )

    def test_hash_status_and_clear(self):
        self.session.enrol(self.people[0])
        digest = self.session.hash_accepted_crop(b"accepted crop")
        self.assertEqual(len(digest), 32)
        self.assertEqual(self.session.hash_status_frame(b"accepted crop", 1).message_type, MessageType.HASH_OK)
        self.session.clear()
        self.assertEqual(self.session.enrolled_count, 0)


if __name__ == "__main__":
    unittest.main()
