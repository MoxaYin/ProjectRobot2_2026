# Test plan and evidence

## Automated checks

Run:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 src/k210/desktop_demo.py
```

The unit tests verify frame round trips, invalid start/checksum/value handling,
three-slot limits, duplicate-quality rejection, known-face mapping, unknown-face
no-match, low-quality no-match, digest length, HASH_OK and session clear.

## Hardware acceptance checks

| ID | Check | Expected result |
|---|---|---|
| H1 | Flash the micro:bit and press A three times. | Digits 1, 2 and 3 appear in sequence. |
| H2 | Press B. | Matrix clears and controller returns to vision mode. |
| H3 | Copy the K210 files and licensed adapter to the board. | PING is sent and the controller remains in a known idle state. |
| H4 | Enrol three consenting participants, one at a time. | Counts reach 1/3, 2/3 and 3/3; no fourth slot is created. |
| H5 | Present a returning participant. | The matching digit appears and clears after timeout. |
| H6 | Present an unknown face. | NO_MATCH and a clear matrix, with no stale digit. |
| H7 | Remove a serial wire. | The display clears within the timeout and recovers after reconnect. |
| H8 | Request clear, then restart. | Previously enrolled faces no longer match. |
| H9 | Inspect the TF card before and after a session. | No participant face gallery or video is written. |

The automated result is stored in `evidence/test-results.txt`. Hardware results
must be recorded only after observation on the actual vehicle.
