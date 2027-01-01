import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from common.protocol import MessageType, ProtocolError, decode_frame, encode_frame


class ProtocolTests(unittest.TestCase):
    def test_round_trip(self):
        for kind, value in [
            (MessageType.PING, 0),
            (MessageType.ENROLL, 3),
            (MessageType.MATCH, 2),
            (MessageType.NO_MATCH, 0),
            (MessageType.HASH_OK, 1),
        ]:
            frame = decode_frame(encode_frame(kind, value))
            self.assertEqual((frame.message_type, frame.value), (kind, value))

    def test_invalid_start(self):
        raw = bytearray(encode_frame(MessageType.MATCH, 1))
        raw[0] = 0
        with self.assertRaises(ProtocolError):
            decode_frame(raw)

    def test_invalid_checksum(self):
        raw = bytearray(encode_frame(MessageType.MATCH, 1))
        raw[3] ^= 1
        with self.assertRaises(ProtocolError):
            decode_frame(raw)

    def test_value_is_bounded(self):
        with self.assertRaises(ProtocolError):
            encode_frame(MessageType.MATCH, 4)


if __name__ == "__main__":
    unittest.main()
