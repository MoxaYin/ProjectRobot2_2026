# ProjectRobot2_2026

Local face-recognition demonstration for a micro:bit robot.

| Field | Value |
|---|---|
| Student | Zhou Xinyi |
| Student ID | 202383890035 |
| Course | Project Semester 5 (IoT) |
| Project period | 25 December 2026 - 1 January 2027 |

## Project summary

The K210 vision module processes camera frames locally. A small session accepts
at most three consenting faces as normalised embeddings in volatile memory. A
match is sent over UART as a five-byte code. The micro:bit maps that code to digit
1, 2 or 3 on its LED matrix. NO_MATCH, CLEAR, FAULT and timeout clear the display.

The project is a classroom prototype. It does not use cloud recognition, record
video, keep a permanent face gallery or make identity, attendance, access or
disciplinary decisions.

## Repository contents

- `agile/`: product backlog, acceptance criteria, three sprint plans, roles,
branch rules and burndown data.
- `src/common/`: serial protocol shared by both sides.
- `src/k210/`: temporary face session, hashing status, desktop demo and hardware
entry point.
- `src/microbit/`: display, button, UART parser and timeout controller.
- `tests/`: automated protocol and session checks.
- `docs/`: architecture, hardware setup, serial protocol, test plan, demo script,
privacy notes and supplied evidence images.
- `evidence/`: captured automated-test and desktop-demo output.

## Quick test

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 src/k210/desktop_demo.py
```

The automated suite contains nine tests. It checks valid and invalid frames,
three-slot limits, known and unknown faces, low-quality rejection, SHA-256 digest
length, HASH_OK and session clear.

## Hardware configuration

The K210 side keeps the vision path separate from the display path. The model
and KPU adapter are laboratory assets, so their licence and source must be
checked. `src/k210/face_backend.py` is the adapter boundary. Do not redistribute
model weights unless their licence permits it. See `docs/hardware_setup.md`.

The micro:bit entry point is `src/microbit/main.py`. Flash it with Mu. Button A
cycles manual digits 1-3. Button B clears and returns to vision mode.

## Serial protocol

`START TYPE VALUE CHECKSUM END`

- START `0xAA`; END `0x55`.
- TYPE identifies PING, ENROLL, MATCH, NO_MATCH, CLEAR, HASH_OK or FAULT.
- VALUE is 0-3. Checksum is TYPE XOR VALUE.
- No face crop, name or long identifier crosses the link.

## Branches and Agile evidence

The repository keeps these role branches after merging them into `main`:

- `product-owner`: scope, priorities and acceptance criteria.
- `scrum-master`: sprint plan, tracking and review controls.
- `developer`: code, tests, documentation and evidence.

Run `git log --graph --oneline --decorate --all` to inspect the merge history.
Use `git branch --list` to confirm that all branches remain present.

## Safety and privacy

Enrolment requires an explicit action. Clear the session before handover and
cover the camera outside the demonstration. SHA-256 is an integrity indicator;
it does not anonymise a face. The permitted use is a controlled educational
demo. Hidden recording, emotion inference, workplace monitoring and high-stakes
decisions are outside scope.

## Licensing

The MIT licence covers original code and documentation in this repository. It
does not grant rights to vendor firmware, trained face models, product images or
micro:bit libraries. See `THIRD_PARTY_NOTICES.md` before redistribution.
