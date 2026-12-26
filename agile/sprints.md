# Sprint plan

| Sprint | Timebox | Goal | Committed work | Evidence |
|---|---|---|---|---|
| 1: trustworthy display | 25-27 Dec | Prove that the controller can show and clear results independently. | Story US-01; UART frame format; manual display states. | Protocol tests and micro:bit code. |
| 2: local recognition | 28-30 Dec | Enrol at most three participants and map a valid match to a digit. | Stories US-02, US-03, US-04. | Session logic, demo script and acceptance checklist. |
| 3: protection and release | 31 Dec-1 Jan | Protect the accepted crop and publish reproducible evidence. | Stories US-05 to US-08. | Hash function, privacy review, tests, branches and README. |

## Sprint review questions

1. Can the display be tested with known inputs before the camera is enabled?
2. Does an unknown or low-quality observation clear the output?
3. Does clearing or restarting remove every enrolled template?
4. Can another person reproduce the documented checks?

## Retrospective decisions

- Keep the display path independent from face recognition.
- Treat a missing message as a failure state rather than keeping the last digit.
- Never claim that SHA-256 anonymises a face.
- Record third-party licence terms before redistribution.
