"""Run a dependency-free simulation of the recognition and serial flow."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.protocol import decode_frame, encode_frame
from k210.session import FaceObservation, FaceSession, DecisionType


def main():
    session = FaceSession()
    people = [
        FaceObservation((1.0, 0.0, 0.0), b"crop-one", 0.95),
        FaceObservation((0.0, 1.0, 0.0), b"crop-two", 0.94),
        FaceObservation((0.0, 0.0, 1.0), b"crop-three", 0.93),
    ]
    for person in people:
        frame = session.enrol(person)
        print("ENROL", frame, decode_frame(encode_frame(frame.message_type, frame.value)))
    decision = session.recognise(people[1])
    frame = decision.as_frame()
    print("MATCH", decision.kind.value, decision.slot, round(decision.score, 3), decode_frame(encode_frame(frame.message_type, frame.value)))
    unknown = FaceObservation((0.7, 0.7, 0.0), b"unknown", 0.92)
    print("UNKNOWN", session.recognise(unknown).as_frame())
    print("HASH", session.hash_status_frame(b"crop-two", 2))
    print("CLEAR", session.clear(), "remaining", session.enrolled_count)


if __name__ == "__main__":
    main()
