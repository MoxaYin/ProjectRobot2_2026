"""micro:bit controller for ProjectRobot2.

Copy this file to the micro:bit with Mu. The matrix can be tested with button A
before the K210 serial link starts. Button B clears the result and returns to
vision mode.
"""
from microbit import button_a, button_b, display, sleep, uart
import time

START = 0xAA
END = 0x55
PING = 0x01
ENROLL = 0x02
MATCH = 0x03
NO_MATCH = 0x04
CLEAR = 0x05
HASH_OK = 0x06
FAULT = 0x07
MESSAGES = (PING, ENROLL, MATCH, NO_MATCH, CLEAR, HASH_OK, FAULT)


def valid_frame(raw):
    if len(raw) != 5 or raw[0] != START or raw[4] != END:
        return None
    kind = raw[1]
    value = raw[2]
    if kind not in MESSAGES or value > 3:
        return None
    if raw[3] != ((kind ^ value) & 0xFF):
        return None
    return kind, value


def show_digit(value):
    if 1 <= value <= 3:
        display.show(str(value))
    else:
        display.clear()


def main():
    uart.init(baudrate=115200, tx=1, rx=2)
    buffer = bytearray()
    manual_digits = (1, 2, 3)
    manual_index = -1
    last_result = 0
    while True:
        if button_a.was_pressed():
            manual_index = (manual_index + 1) % 3
            show_digit(manual_digits[manual_index])
            last_result = time.ticks_ms()
        if button_b.was_pressed():
            manual_index = -1
            last_result = 0
            display.clear()
            uart.write(bytes((START, CLEAR, 0, CLEAR, END)))
        incoming = uart.read(1)
        if incoming:
            buffer.extend(incoming)
        while len(buffer) >= 5:
            if buffer[0] != START:
                del buffer[0]
                continue
            parsed = valid_frame(buffer[:5])
            if parsed is None:
                del buffer[0]
                continue
            kind, value = parsed
            del buffer[:5]
            if kind == MATCH or kind == HASH_OK:
                manual_index = -1
                last_result = value
                show_digit(value)
            elif kind == NO_MATCH or kind == CLEAR or kind == FAULT:
                manual_index = -1
                last_result = 0
                display.clear()
        if last_result and time.ticks_diff(time.ticks_ms(), last_result) > 5000:
            if manual_index == -1:
                display.clear()
                last_result = 0
        sleep(20)


main()
