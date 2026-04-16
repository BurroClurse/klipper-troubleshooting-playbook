# klipper-troubleshooting-playbook

Private technical documentation repository for an Ender 3 Pro running a Klipper-based control stack. This repository is structured as a troubleshooting playbook and systems documentation project rather than a general hobby archive.

## Purpose

This repository documents a real printer platform with an emphasis on:

- troubleshooting discipline
- hardware and software integration
- embedded Linux administration on Raspberry Pi
- networking stability and host reliability
- repeatable, sanitized technical documentation

## Project scope

The source platform is an Ender 3 Pro with a Raspberry Pi host and a Klipper, Moonraker, and Fluidd software stack. The documentation focuses on documented issues, tested changes, operating constraints, and remaining uncertainty where a final root cause or final fix was not provided.

## Environment summary

| Area | Documented value |
| --- | --- |
| Printer | Ender 3 Pro |
| Mainboard | BTT SKR Mini E3 V3.0 |
| Stepper drivers | TMC2209 on all motion axes and extruder |
| Host | Raspberry Pi 3 A+ |
| Host OS | Raspberry Pi OS 64-bit Lite |
| UI and API stack | Klipper, Moonraker, Fluidd |
| Extruder | Creality Sprite Extruder Pro |
| Z-axis modification | KevinAkasam belt-driven dual Z-axis mod |
| Input shaping hardware | BTT ADXL345 accelerometer |
| Display | Bit Pi TFT50 V2.1 DSI + UART touchscreen |
| Fan | Noctua NF-A4x20 5V PWM fan |

## Repository layout

| Path | Purpose |
| --- | --- |
| `docs/` | Environment, system, network, and summary documentation |
| `troubleshooting/` | Issue-focused writeups using a consistent incident template |
| `configs/` | Sanitized configuration guidance and safe excerpt patterns |
| `diagrams/` | System and wiring documentation in Markdown form |
| `artifacts/` | Reserved for sanitized screenshots, logs, and before/after evidence |
| `portfolio/` | Short statement of portfolio relevance and project value |

## Documentation standards

- Only documented facts are included as facts.
- Unconfirmed details are marked `Needs confirmation`.
- Sensitive information is excluded by default.
- Final root cause claims are not stated unless explicitly supported.
- Reusable structure is favored over narrative detail.

## How to use this repository

1. Start with `docs/system-overview.md` and `docs/network-setup.md` for environment context.
2. Use `docs/known-issues-index.md` to locate issue-specific writeups.
3. Review `troubleshooting/` files for structured incident records.
4. Use `configs/` and `diagrams/` as sanitized reference material only.

## Current documentation focus

- intermittent `MCU shutdown: timer too close` during prints
- deprecated MCU code warning related to missing `STEPPER_STEP_BOTH_EDGE`
- Raspberry Pi boot and storage planning
- UART touchscreen integration
- PWM fan control integration
- Wi-Fi stability and BSSID pinning
- slicer and model warnings affecting print stability review

## Privacy and sanitization

This repository is intended for private GitHub use. Before any push to GitHub, confirm that:

- the correct GitHub account is connected or signed in
- the repository should remain private
- no sensitive IPs, credentials, or private logs are included

## Status

This is an initial structured draft based on supplied project facts only. Several sections intentionally retain `Needs confirmation` markers where implementation detail, chronology, logs, or final outcomes were not provided.
