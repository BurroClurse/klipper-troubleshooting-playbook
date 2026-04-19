# Bootloader and Flashing Notes

## Summary

This guide captures the official Klipper bootloader and bootloader-entry material most relevant to a printer that uses a physical serial connection to the MCU and may need future firmware maintenance.

## Environment

| Area | Documented value |
| --- | --- |
| Mainboard | BTT SKR Mini E3 V3.0 |
| Host-to-board connection note | Raspberry Pi host using UART in current documentation |
| `restart_method` | `command` in sanitized `printer.cfg` |

## Symptoms

- uncertainty about how Klipper requests bootloader entry
- uncertainty about whether USB-serial or physical-serial instructions apply
- uncertainty about which bootloader path is relevant for future maintenance

## Possible causes considered

- confusion between virtual serial and physical serial bootloader-entry methods
- board-specific bootloader details not yet documented in the repo
- flashing guidance copied from the wrong MCU family or board variant

## What was tested

This file is a documentation reference based on the official Klipper bootloader pages. It is not a local board-flash record. `Needs confirmation`

Official points most relevant to this repo:

- Klipper documents different bootloader-entry methods for virtual serial, physical serial, and CAN
- when a physical serial port is used on the MCU, Klipper documents a special serial string that can request the bootloader
- if Katapult is installed, Klipper will request Katapult first on reboot; otherwise it may try a platform-specific bootloader

## What changed

This repository now includes a bootloader reference so future firmware-maintenance notes are grounded in official Klipper documentation instead of ad hoc recollection.

## Result

The repository now preserves the distinction between:

- general bootloader concepts
- bootloader-entry methods
- board-specific flashing details that still require confirmation before being documented as final

## Remaining uncertainty

- the exact bootloader path used on this specific SKR Mini E3 V3.0 setup is not documented in the repository yet
- no local flashing transcript or firmware build settings were provided
- no verified board-specific bootloader procedure was supplied for this repo

## Preventive guidance

- document the exact MCU type, bootloader choice, and flash method before publishing a board-specific flashing procedure
- avoid assuming USB-ACM instructions apply when the active setup uses a physical serial connection
- keep future flashing notes tied to official Klipper bootloader documentation and confirmed local board details

## Official references

- [Klipper Bootloaders](https://www.klipper3d.org/Bootloaders.html)
- [Klipper Bootloader Entry](https://www.klipper3d.org/Bootloader_Entry.html)
