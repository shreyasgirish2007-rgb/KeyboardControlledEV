# KeyboardControlledEV

Keyboard-controlled EV prototype software, Proteus simulation files, ESP32 firmware, and CAD documentation.

## Included

- `KeyboardController - Final.py.py` – primary keyboard and network controller
- `EV_Simulation_*` – Proteus design and local keyboard controller assets
- `EV_WebController_*` – web controller variant
- `Arduino Code for ESP32.hex` – compiled ESP32 firmware
- `Caed.txt` and `Dimensions.pdf` – chassis specification and drawing
- `EV - Simulation Proteus.zip` – supplied Proteus design archive

Before running a controller, replace `YOUR_ESP32_IP` with the ESP32's current LAN address. The local-only Proteus controller uses loopback. The VSPE installation bundle and machine-specific Proteus workspace are not included; install VSPE separately if you use the virtual COM-port bridge.

## Data handling

No dataset folders or participant data are included. `.gitignore` excludes dataset folders, tabular data, machine-specific workspaces, and local build artifacts.
