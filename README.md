# klipper-troubleshooting-playbook

Technical documentation for an Ender 3 Pro running a Klipper-based control stack. This repository is organized as an instructional troubleshooting playbook: it documents the environment, records issue-specific investigations, preserves uncertainty where needed, and keeps configs and artifacts sanitized for safe sharing.

## What You Can Learn Here

- How to document Klipper issues with confirmed facts separated from interpretation
- How to troubleshoot across printer hardware, host configuration, networking, and firmware updates
- How to keep configuration excerpts and supporting artifacts sanitized
- How to use a personal AI model to analyze repo-grounded Klipper issues without turning the model loose on undocumented assumptions

## Documented Platform

| Area | Documented value |
| --- | --- |
| Printer | Ender 3 Pro |
| Mainboard | BTT SKR Mini E3 V3.0 |
| Stepper drivers | TMC2209 on all motion axes and extruder |
| Host | Raspberry Pi 3 A+ |
| Host OS | Raspberry Pi OS 64-bit Lite |
| Control stack | Klipper, Moonraker, Mainsail, KlipperScreen |
| Extruder | Creality Sprite Extruder Pro |
| Z-axis modification | KevinAkasam belt-driven dual Z-axis mod |
| Input shaping hardware | BTT ADXL345 accelerometer |
| Display | Bit Pi TFT50 V2.1 DSI + UART touchscreen |
| Fan | Noctua NF-A4x20 5V PWM fan |

## Repository Layout

| Path | Purpose |
| --- | --- |
| `docs/` | Environment, system, network, and workflow documentation |
| `troubleshooting/` | Issue-focused writeups using a consistent evidence-first template |
| `configs/` | Sanitized configuration guidance, excerpts, and redaction checklists |
| `diagrams/` | Wiring and system architecture notes |
| `artifacts/` | Reserved for sanitized logs, screenshots, and before/after evidence |
| `portfolio/` | Short summary of the project’s technical value |

## Recommended Reading Path

1. Start with `docs/system-overview.md` for platform context.
2. Read `docs/network-setup.md` and `docs/software-stack.md`.
3. Use `docs/known-issues-index.md` to jump to issue-specific records.
4. Review `troubleshooting/` for structured incident writeups.
5. Use `configs/` and `diagrams/` as sanitized reference material.

## AI-Assisted Workflow

This repo works well with a personal local model when you want grounded help interpreting documented configs and troubleshooting notes.

Recommended workflow:

1. Collect only the relevant sanitized files for the question.
2. Attach the matching config excerpts and troubleshooting docs together.
3. Use a grounded prompt that forces the model to quote exact lines and preserve `Needs confirmation` markers.
4. Treat model suggestions as interpretation until they are backed by the repository.
5. Ask before destructive changes such as firmware flashing or broad config replacement.

See `docs/local-model-prompt-template.md` for a reusable prompt template and runtime guidance. The documented example settings are:

- `thinking`: enabled
- `temperature`: `0.4`

`LM Studio` is a good local runner for this workflow, and other OpenAI-compatible local runners can work too. Claude can also be used, but it is optional and not required by this repository.

## Documentation Standards

- Only documented facts are included as facts.
- Unconfirmed details are marked `Needs confirmation`.
- Sensitive information is excluded by default.
- Final root-cause claims are not stated unless explicitly supported.
- Reusable structure is favored over narrative detail.

## Current Documentation Focus

- intermittent `MCU shutdown: timer too close` during prints
- deprecated MCU code warning related to missing `STEPPER_STEP_BOTH_EDGE`
- Raspberry Pi boot and storage planning
- UART touchscreen integration
- PWM fan control integration
- Wi-Fi stability and BSSID pinning
- slicer and model warnings affecting print stability review
- TMC2209 UART bus diagnostics
- BLTouch and bed mesh interaction
- ADXL345 and input-shaper calibration workflow
- bootloader and firmware-maintenance notes
- Klipper upgrade-change watchpoints

## Sanitization Notes

Before publishing new logs, screenshots, or config excerpts:

- remove credentials, tokens, private IPs, hostnames, and private URLs
- preserve only the configuration needed to explain the issue
- keep `Needs confirmation` markers where the source material remains incomplete
