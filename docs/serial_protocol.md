# Serial protocol

Each frame contains five bytes:

`START  TYPE  VALUE  CHECKSUM  END`

- START: `0xAA`
- END: `0x55`
- VALUE: `0` to `3`
- CHECKSUM: bitwise XOR of TYPE and VALUE

| Type | Name | Meaning |
|---|---|---|
| 0x01 | PING | Vision side is ready. |
| 0x02 | ENROLL | A consenting face was assigned to slot 1-3. |
| 0x03 | MATCH | A local template matched slot 1-3. |
| 0x04 | NO_MATCH | Unknown, ambiguous, poor quality or no current match. |
| 0x05 | CLEAR | Clear the displayed result and session. |
| 0x06 | HASH_OK | A 32-byte SHA-256 digest was produced for a slot. |
| 0x07 | FAULT | Invalid camera, serial or internal state. |

The receiver rejects an incorrect start, end, type, range or checksum. A missing
frame is handled by the display timeout. The protocol carries no names, images
or long identifiers.
