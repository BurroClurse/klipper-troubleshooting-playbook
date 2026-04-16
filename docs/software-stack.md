# Software Stack

## Summary

This document records the control software and related operating context that were explicitly provided.

## Stack overview

| Layer | Documented component |
| --- | --- |
| Host operating system | Raspberry Pi OS 64-bit Lite |
| Motion firmware stack | Klipper |
| API layer | Moonraker |
| Web interface | Fluidd |

## Host responsibilities

The Raspberry Pi host is documented as the platform responsible for:

- running the Klipper host components
- providing Moonraker API services
- serving the Fluidd interface
- managing attached interfaces relevant to UART, SPI, I2C, and PWM fan control

## Configuration-sensitive areas

The following areas appear configuration-sensitive based on the documented issue set:

- MCU timing behavior during prints
- deprecated MCU code warning handling
- UART display integration
- host boot and storage planning
- Wi-Fi profile stability
- fan PWM control requirements

## Known unknowns

- Specific package versions were not provided. `Needs confirmation`
- Klipper, Moonraker, and Fluidd update state was not provided. `Needs confirmation`
- Service management details were not provided. `Needs confirmation`
- Any custom scripts or automation beyond the main stack were not provided. `Needs confirmation`

## Related troubleshooting documents

- `troubleshooting/mcu-shutdown-timer-too-close.md`
- `troubleshooting/deprecated-code-stepper-both-edge.md`
- `troubleshooting/uart-tft50v2-setup.md`
- `troubleshooting/raspberry-pi-boot-and-storage.md`
