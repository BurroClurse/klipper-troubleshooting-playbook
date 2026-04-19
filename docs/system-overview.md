# System Overview

## Objective

This document summarizes the documented hardware and software environment for the printer platform represented in this repository.

## Platform summary

| Component area | Documented configuration |
| --- | --- |
| Printer platform | Ender 3 Pro |
| Motion control board | BTT SKR Mini E3 V3.0 |
| Stepper drivers | TMC2209 on all motion axes and extruder |
| Host system | Raspberry Pi 3 A+ |
| Host operating system | Raspberry Pi OS 64-bit Lite |
| Control stack | Klipper, Moonraker, Mainsail, KlipperScreen |
| Extruder | Creality Sprite Extruder Pro |
| Z-axis modification | KevinAkasam belt-driven dual Z-axis mod |
| Input shaping hardware | BTT ADXL345 accelerometer |
| Display subsystem | Bit Pi TFT50 V2.1 DSI + UART touchscreen |
| Auxiliary cooling | Noctua NF-A4x20 5V PWM fan |

## Operating characteristics

| Setting | Documented value |
| --- | --- |
| Max velocity | 165 mm/s |
| Square corner velocity | 2.5 mm/s |
| Acceleration | 4250 mm/s² |
| Min cruise ratio | 50% |
| Pressure advance | 0.045 |
| Pressure advance smooth time | 0.04 s |
| Input shaping | Enabled and calibrated to 4250 mm/s² |

## Interface notes

The following Raspberry Pi interface notes were documented:

- GPIO 18 used for PWM fan control
- UART on GPIO 14 and GPIO 15
- I2C enabled
- SPI enabled

## Documentation boundaries

- No firmware versions were provided. `Needs confirmation`
- No serial device mappings were provided. `Needs confirmation`
- No finalized wiring pinout beyond the documented interface notes was provided. `Needs confirmation`
- No build chronology or change dates were provided. `Needs confirmation`

## Related documents

- `docs/hardware-inventory.md`
- `docs/software-stack.md`
- `docs/network-setup.md`
- `diagrams/system-architecture.md`
- `diagrams/wiring-notes.md`
