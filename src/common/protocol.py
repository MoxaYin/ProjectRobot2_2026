"""Compact serial protocol shared by the K210 and micro:bit sides.

The implementation uses only Python syntax available in MicroPython and CPython.
"""
from enum import IntEnum

START = 0xAA
END = 0x55
MAX_VALUE = 3


class MessageType(IntEnum):
    PING = 0x01
    ENROLL = 0x02
    MATCH = 0x03
    NO_MATCH = 0x04
    CLEAR = 0x05
    HASH_OK = 0x06
    FAULT = 0x07


class ProtocolError(ValueError):
    """Raised when a serial frame is incomplete or invalid."""


class Frame:
    def __init__(self, message_type, value=0):
        self.message_type = MessageType(message_type)
        self.value = int(value)
        if not 0 <= self.value <= MAX_VALUE:
            raise ProtocolError("value must be between 0 and 3")

    def __eq__(self, other):
        return (
            isinstance(other, Frame)
            and self.message_type == other.message_type
            and self.value == other.value
        )

    def __repr__(self):
        return f"Frame({self.message_type.name}, {self.value})"


def checksum(message_type, value):
    return (int(message_type) ^ int(value)) & 0xFF


def encode_frame(message_type, value=0):
    frame = Frame(message_type, value)
    return bytes(
        [START, int(frame.message_type), frame.value, checksum(frame.message_type, frame.value), END]
    )


def decode_frame(raw):
    data = bytes(raw)
    if len(data) != 5:
        raise ProtocolError("frame must contain exactly five bytes")
    if data[0] != START or data[4] != END:
        raise ProtocolError("invalid start or end marker")
    try:
        message_type = MessageType(data[1])
    except ValueError as exc:
        raise ProtocolError("unknown message type") from exc
    if data[2] > MAX_VALUE:
        raise ProtocolError("value must be between 0 and 3")
    if data[3] != checksum(message_type, data[2]):
        raise ProtocolError("checksum mismatch")
    return Frame(message_type, data[2])
