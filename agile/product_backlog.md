# Product backlog and acceptance criteria

Product owner: Zhou Xinyi (also acts as Scrum Master and developer in this individual project).

## Product goal

Build a small local face-recognition robot that is understandable to a user standing in front of it. The camera and recognition run on the K210 vision module. The micro:bit shows the result on its LED matrix.

## User stories

| ID | Priority | User story | Acceptance criteria |
|---|---:|---|---|
| US-01 | 1 | As an operator, I want to test the LED display without the camera so that a display fault is easy to isolate. | Button A cycles 1, 2 and 3. Button B clears the digit and returns to vision mode. |
| US-02 | 2 | As a consenting participant, I want to enrol only after an explicit action so that the device never captures my face passively. | Enrollment occurs only after a command, accepts one valid face, and uses at most three session slots. |
| US-03 | 2 | As a participant, I want a recognised face to produce a visible digit so that I can understand the software result. | A valid match produces the corresponding digit on the micro:bit. |
| US-04 | 3 | As an operator, I want an unknown or poor-quality frame to produce no match so that the display does not show a stale identity. | No-match and timeout clear the result. |
| US-05 | 3 | As a privacy-conscious user, I want to clear the session and avoid a stored face gallery. | Clear and power removal make all enrolled faces unrecognisable in the next session. |
| US-06 | 4 | As a developer, I want a small UART protocol that rejects malformed frames. | Only defined message types and values are accepted. Startup, end and checksum are verified. |
| US-07 | 4 | As a reviewer, I want a visible integrity status after hashing an accepted crop. | HASH_OK appears only after SHA-256 produces a digest of the required length. |
| US-08 | 5 | As an assessor, I want evidence of Agile planning and role-based Git history. | Three named branches contain relevant work and remain present after merge to main. |

## Scope limits

- Maximum three participants in one session.
- Controlled indoor demonstration only.
- No network service, permanent face gallery or background capture.
- No identity verification, attendance, emotion recognition or access decision.
- No high-stakes use.

## Definition of done

A story is complete when the code or document is reviewed, tests or acceptance checks are recorded, the relevant branch is merged into main and no protected role branch is deleted.
