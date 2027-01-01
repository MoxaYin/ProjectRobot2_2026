# Architecture

The system separates the vision path from the visible controller output.

1. The K210 camera captures one frame.
2. The licensed lab face backend detects a consenting face and returns an
   embedding and a temporary crop.
3. `FaceSession` validates quality, assigns at most three RAM slots, compares
   the embedding and returns MATCH or NO_MATCH.
4. Only a five-byte code crosses UART. No face image crosses the link.
5. The micro:bit maps a valid result to digit 1, 2 or 3 and clears the matrix on
   no match, clear or timeout.

## Separation of concerns

- `src/k210/session.py`: bounded enrolment, matching and hash status.
- `src/common/protocol.py`: frame construction and validation.
- `src/microbit/main.py`: display state, manual test mode and timeout.
- `src/k210/main.py`: hardware entry point and UART connection.

## Safety choices

A RECOGNISING result is probabilistic, while an illuminated digit looks definite.
The display therefore clears on no match or timeout. Manual digits are separate
from recognition mode. A malformed serial frame cannot update the display.
