# Known Issues Index

## Summary

This index provides a normalized view of the documented issue areas currently represented in the repository.

| Issue | Area | Current documented state | Primary reference |
| --- | --- | --- | --- |
| `MCU shutdown: timer too close` | Print runtime stability | Intermittent issue documented during prints; final root cause not provided | `troubleshooting/mcu-shutdown-timer-too-close.md` |
| Missing `STEPPER_STEP_BOTH_EDGE` warning | Firmware or host feature compatibility | Warning documented; final handling not provided | `troubleshooting/deprecated-code-stepper-both-edge.md` |
| Raspberry Pi boot and storage planning | Host reliability | Planning topic documented; final storage design not provided | `troubleshooting/raspberry-pi-boot-and-storage.md` |
| UART touchscreen setup | Peripheral integration | Integration notes documented; implementation detail incomplete | `troubleshooting/uart-tft50v2-setup.md` |
| PWM fan control integration | Electrical and host GPIO integration | Interface notes documented; final control implementation detail incomplete | `troubleshooting/pwm-fan-control-noctua-5v.md` |
| Wi-Fi stability and BSSID pinning | Network reliability | Stabilization steps documented; final measured validation detail not provided | `troubleshooting/wifi-stability-and-bssid-pinning.md` |
| Model and slicer warnings | Print preparation quality | Warning categories documented; file-specific resolution detail not provided | `troubleshooting/print-stability-and-model-warnings.md` |

## Prioritization notes

The following areas are reasonable candidates for early documentation priority:

- runtime stability during active printing
- network reliability for host access and management
- host boot and storage decisions affecting service continuity

Prioritization order for future work remains project-dependent. `Needs confirmation`
