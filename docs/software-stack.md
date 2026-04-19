# Software Stack

## Summary

This document records the control software and related operating context for this platform. Component versions below were read directly from Moonraker's update manager on 2026-04-19.

## Stack overview

| Layer | Component | Version (2026-04-19) |
| --- | --- | --- |
| Host operating system | Raspberry Pi OS 64-bit Lite | — |
| Motion firmware (host) | Klipper | `v0.13.0-623-gaea1bcf56` |
| Motion firmware (MCU) | Klipper (STM32G0B1, SKR Mini E3 V3.0) | `v0.13.0-623-gaea1bcf56` (reflashed 2026-04-19 to match host) |
| API layer | Moonraker | `v0.10.0-19-g1ed102e` |
| Web interface | Mainsail | `v2.17.0` |
| Mainsail config overlay | `mainsail-config` | `v1.2.1-1-gff3869a6` |
| On-printer touchscreen UI | KlipperScreen | `v0.4.6-71-g05683191` |

All components reported `commits_behind: 0` at the time of audit.

## Host responsibilities

The Raspberry Pi host is responsible for:

- running the Klipper host process (`klippy`) and owning serial-over-UART communication to the MCU via `/dev/ttyAMA0` (GPIO 14/15)
- providing the Moonraker API over port 7125
- serving the Mainsail web UI through nginx (bound on port 80)
- providing the KlipperScreen UI on the attached TFT50 display
- managing attached interfaces relevant to UART, SPI, I2C, and PWM fan control

## Configuration-sensitive areas

- MCU timing behavior during prints
- MCU feature-flag alignment between host and firmware after Klipper upgrades (see `troubleshooting/deprecated-code-stepper-both-edge.md`)
- UART transport selection on the SKR Mini E3 V3.0 — USART2 (PA3/PA2) for TFT header, not USART1
- host boot and storage planning
- Wi-Fi profile stability
- fan PWM control requirements

## Upgrade posture

- Moonraker's update manager is configured for `dev` channel on git-repo components (Klipper, Moonraker, mainsail-config, KlipperScreen) and `stable` for the Mainsail web client
- `startup_warnings: []` and `failed_components: []` observed on 2026-04-19 audit
- Host and MCU Klipper versions must be refreshed together; leaving the MCU behind produces `STEPPER_STEP_BOTH_EDGE`-style deprecation warnings and, eventually, hard feature removals

## Known unknowns

- Specific Debian package versions on the host OS were not captured. `Needs confirmation`
- Service-management specifics (systemd unit customizations beyond stock) were not captured. `Needs confirmation`
- Custom automation scripts beyond the `scripts/` folder in this repo were not captured. `Needs confirmation`

## Related troubleshooting documents

- `troubleshooting/mcu-shutdown-timer-too-close.md`
- `troubleshooting/deprecated-code-stepper-both-edge.md`
- `troubleshooting/uart-tft50v2-setup.md`
- `troubleshooting/bootloader-and-flashing-notes.md`
- `troubleshooting/raspberry-pi-boot-and-storage.md`
