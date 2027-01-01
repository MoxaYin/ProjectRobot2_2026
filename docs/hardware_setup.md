# Hardware setup

## Intended equipment

- K210 vision module with camera, LCD and local storage card.
- micro:bit V2 on a TINYBIT-compatible robot chassis.
- Battery pack, switch and motor board.
- UART link from K210 UART1 to micro:bit P1/P2.

## Configure the vision side

1. Use a firmware image supported by the K210 module.
2. Copy the shareable files in `src/common` and `src/k210` to the device.
3. Place the licensed model adapter beside `src/k210/face_backend.py` under the
   module name `vendor_face_backend.py`.
4. Confirm that the vendor image, model, firmware and adapter licence permit the
   intended use. Model weights are not included in this repository.
5. Run the desktop demo first: `python3 src/k210/desktop_demo.py`.

## Configure the micro:bit

Open `src/microbit/main.py` with Mu, select the micro:bit board and flash it.
Before connecting UART, press A to check digits 1, 2 and 3. Press B to clear.

## Practical checks

- Confirm a common ground between boards.
- Keep wires away from wheels.
- Cover the camera outside a consented exercise.
- Clear the session before another group uses the device.
- Do not connect a permanent face database or network service.
