# klipper-troubleshooting-playbook

Private technical documentation repository for an Ender 3 Pro running a Klipper-based control stack. This repository is structured as a troubleshooting playbook and systems documentation project rather than a general hobby archive.

## Overview

This repository documents a real printer platform with an emphasis on structured troubleshooting, hardware and software integration, embedded Linux administration, and repeatable technical documentation.

It is designed as a private portfolio-quality playbook rather than a casual project log.

## Why this repository matters

- 🔧 Real-world troubleshooting on a live hardware and software platform
- 🧭 Clear technical writing with explicit evidence boundaries
- 🖧 Cross-layer thinking across printer hardware, host configuration, and networking
- 📝 Reusable documentation that is structured for later handoff and review

## What this repository is

This repository is organized as a technical playbook instead of a chronological build log. The goal is to make it easy to understand:

- the environment
- the symptoms
- the possible causes considered
- what was tested
- what changed
- the result
- what remains uncertain

Not every issue is presented as fully resolved. The value of the repository is in how the work is documented: confirmed facts are separated from interpretation, uncertainty is preserved, and sensitive information is excluded by default.

## 📌 Project scope

The source platform is an Ender 3 Pro with a Raspberry Pi host and a Klipper, Moonraker, and Mainsail software stack. The documentation focuses on documented issues, tested changes, operating constraints, and remaining uncertainty where a final root cause or final fix was not provided.

## 🧱 Environment summary

| Area | Documented value |
| --- | --- |
| Printer | Ender 3 Pro |
| Mainboard | BTT SKR Mini E3 V3.0 |
| Stepper drivers | TMC2209 on all motion axes and extruder |
| Host | Raspberry Pi 3 A+ |
| Host OS | Raspberry Pi OS 64-bit Lite |
| UI and API stack | Klipper, Moonraker, Mainsail, KlipperScreen |
| Extruder | Creality Sprite Extruder Pro |
| Z-axis modification | KevinAkasam belt-driven dual Z-axis mod |
| Input shaping hardware | BTT ADXL345 accelerometer |
| Display | Bit Pi TFT50 V2.1 DSI + UART touchscreen |
| Fan | Noctua NF-A4x20 5V PWM fan |

## 🗂 Repository layout

| Path | Purpose |
| --- | --- |
| `docs/` | Environment, system, network, and summary documentation |
| `troubleshooting/` | Issue-focused writeups using a consistent incident template |
| `configs/` | Sanitized configuration guidance and safe excerpt patterns |
| `diagrams/` | System and wiring documentation in Markdown form |
| `artifacts/` | Reserved for sanitized screenshots, logs, and before/after evidence |
| `portfolio/` | Short statement of portfolio relevance and project value |

## 💼 What this repository demonstrates

| Area | Evidence in repository |
| --- | --- |
| Embedded Linux administration | Raspberry Pi host OS, interface notes, boot and storage planning, network stabilization documentation |
| Hardware and software integration | Klipper host stack, mainboard, drivers, display, accelerometer, and fan integration notes |
| Troubleshooting discipline | Consistent issue templates, documented symptoms, explicit uncertainty, preventive guidance |
| Systems thinking | Cross-layer treatment of printer hardware, host configuration, and network behavior |
| Documentation quality | Sanitized structure, reusable Markdown files, separation of facts from assumptions |

## 🧪 Troubleshooting method

The issue records follow a consistent format:

1. Define the environment.
2. Record the observed symptoms.
3. Separate possible causes from confirmed causes.
4. Record what was tested and what changed.
5. State the result without overstating certainty.
6. Preserve remaining uncertainty and preventive guidance.

## 🚀 Recommended reading path

1. Start with `docs/system-overview.md` for platform context.
2. Read `docs/network-setup.md` for host connectivity context.
3. Use `docs/known-issues-index.md` to find issue-specific records quickly.
4. Review `troubleshooting/` for structured incident writeups.
5. Use `configs/` and `diagrams/` as sanitized reference material.

## 📂 Current documentation focus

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

## 🔍 Representative technical themes

- print runtime stability under documented motion settings
- host-side reliability and storage planning on Raspberry Pi
- peripheral integration through UART, SPI, I2C, and GPIO
- Wi-Fi stability in a mesh network environment
- sanitized configuration and artifact handling for private documentation

## ✅ Documentation standards

- Only documented facts are included as facts.
- Unconfirmed details are marked `Needs confirmation`.
- Sensitive information is excluded by default.
- Final root cause claims are not stated unless explicitly supported.
- Reusable structure is favored over narrative detail.

## 🔒 Privacy and sanitization

This repository is intended for private GitHub use. Before any push, confirm that:

- the correct GitHub account is connected or signed in
- the repository should remain private
- no sensitive IPs, credentials, or private logs are included

## Status

This is an initial structured draft based on supplied project facts only. Several sections intentionally retain `Needs confirmation` markers where implementation detail, chronology, logs, or final outcomes were not provided.
