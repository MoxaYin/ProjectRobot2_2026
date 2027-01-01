"""MicroPython entry point for a K210 vision module.

The hardware API differs between vendor firmware images. ``face_backend.py``
is the small adapter boundary for the licensed lab face model.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.protocol import MessageType, encode_frame
from k210.face_backend import load_backend
from k210.session import DecisionType, FaceSession


def run_hardware():
    from fpioa_manager import fm
    from machine import UART
    import sensor

    fm.register(35, fm.fpioa.UART1_TX, force=True)
    fm.register(34, fm.fpioa.UART1_RX, force=True)
    uart = UART(UART.UART1, 115200, timeout=1000, read_buf_len=4096)
    sensor.reset()
    sensor.set_pixformat(sensor.RGB565)
    sensor.set_framesize(sensor.QVGA)
    sensor.skip_frames(time=500)
    backend = load_backend()
    session = FaceSession()
    uart.write(encode_frame(MessageType.PING, 0))
    while True:
        observation = backend.process(sensor.snapshot())
        if observation is not None:
            try:
                session.enrol(observation)
                uart.write(encode_frame(MessageType.ENROLL, session.enrolled_count))
            except ValueError:
                decision = session.recognise(observation)
                uart.write(decision.as_frame())
                if decision.kind is DecisionType.MATCH:
                    uart.write(
                        session.hash_status_frame(
                            observation.crop_bytes, decision.slot + 1
                        )
                    )


def main():
    try:
        run_hardware()
    except ImportError:
        raise SystemExit("K210 firmware modules are not available on this computer")


if __name__ == "__main__":
    main()
