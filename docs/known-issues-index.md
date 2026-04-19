# Known Issues Index

## Summary

This index provides a normalized view of the documented issue areas currently represented in the repository.

| Issue | Area | Current documented state | Primary reference |
| --- | --- | --- | --- |
| `MCU shutdown: timer too close` | Print runtime stability | Intermittent issue documented during prints; final root cause not provided | `troubleshooting/mcu-shutdown-timer-too-close.md` |
| Missing `STEPPER_STEP_BOTH_EDGE` warning | Firmware or host feature compatibility | Resolved 2026-04-19 by MCU reflash to `v0.13.0-623` matching host | `troubleshooting/deprecated-code-stepper-both-edge.md` |
| Raspberry Pi boot and storage planning | Host reliability | Planning topic documented; final storage design not provided | `troubleshooting/raspberry-pi-boot-and-storage.md` |
| UART touchscreen setup | Peripheral integration | Integration notes documented; implementation detail incomplete | `troubleshooting/uart-tft50v2-setup.md` |
| PWM fan control integration | Electrical and host GPIO integration | Interface notes documented; final control implementation detail incomplete | `troubleshooting/pwm-fan-control-noctua-5v.md` |
| Wi-Fi stability and BSSID pinning | Network reliability | Stabilization steps documented; final measured validation detail not provided | `troubleshooting/wifi-stability-and-bssid-pinning.md` |
| Model and slicer warnings | Print preparation quality | Warning categories documented; file-specific resolution detail not provided | `troubleshooting/print-stability-and-model-warnings.md` |

## Official-reference additions

The following repo additions are reference-driven troubleshooting notes aligned with the current documented configuration:

| Topic | Why it was added | Primary reference |
| --- | --- | --- |
| Configuration checks and commissioning | Adds official post-change verification steps for heaters, endstops, steppers, and homing | `troubleshooting/config-checks-and-commissioning.md` |
| TMC2209 UART bus | Adds source-backed guidance for IFCNT errors, `DUMP_TMC`, and current-setting cautions | `troubleshooting/tmc2209-uart-bus.md` |
| BLTouch, probe behavior, and bed mesh bounds | Adds official probe-test and mesh-bound guidance tied to current probe settings | `troubleshooting/bltouch-probe-and-bed-mesh.md` |
| Input shaper and ADXL345 calibration | Adds official ADXL workflow and shaper-selection methodology | `troubleshooting/input-shaper-and-adxl345-calibration.md` |
| Bootloader and flashing notes | Adds official bootloader-entry guidance for future firmware maintenance | `troubleshooting/bootloader-and-flashing-notes.md` |
| Klipper upgrade breaking changes | Adds an upgrade watchlist tied to the current config themes | `troubleshooting/klipper-upgrade-breaking-changes.md` |

## Prioritization notes

The following areas are reasonable candidates for early documentation priority:

- runtime stability during active printing
- network reliability for host access and management
- host boot and storage decisions affecting service continuity

Prioritization order for future work remains project-dependent. `Needs confirmation`
