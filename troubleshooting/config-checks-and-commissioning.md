# Configuration Checks and Commissioning

## Summary

This guide captures the official Klipper configuration-check sequence most relevant to this platform. It is intended as a structured commissioning and re-validation reference after wiring changes, firmware changes, or major configuration edits.

## Environment

| Area | Documented value |
| --- | --- |
| Printer | Ender 3 Pro |
| Mainboard | BTT SKR Mini E3 V3.0 |
| Stepper drivers | TMC2209 on all motion axes and extruder |
| Host | Raspberry Pi 3 A+ |
| Control stack | Klipper, Moonraker, Mainsail, KlipperScreen |

## Symptoms

- endstops report incorrect state
- an axis does not move or moves in the wrong direction
- a stepper oscillates incorrectly during testing
- the extruder moves in the wrong direction
- homing fails after a board or config change

## Possible causes considered

- incorrect `enable_pin`, `step_pin`, or `dir_pin`
- inverted or miswired endstop input
- incorrect pull-up handling on an endstop pin
- incorrect `rotation_distance`
- extruder direction mismatch

## What was tested

This file is a reference workflow derived from Klipper's official `Config_checks` documentation, not a record of a fully executed local commissioning run. `Needs confirmation`

High-value checks to preserve in this repo:

1. `M112` to verify shutdown behavior and confirm temperatures do not continue rising.
2. heater verification for both extruder and bed.
3. manual free-movement check plus `M84` if motors do not release.
4. `QUERY_ENDSTOPS` with each endstop manually triggered.
5. `STEPPER_BUZZ STEPPER=<name>` for each axis and, when appropriate, the extruder.
6. `G28` after endstops and steppers have been verified.

## What changed

This repository now includes a dedicated commissioning reference based on Klipper's official check sequence so future board, wiring, or config edits can be validated consistently.

## Result

The repository now documents a repeatable post-change verification path for pins, endstops, step direction, and extruder movement.

## Remaining uncertainty

- no full local commissioning log has been included yet
- no board-specific verification timestamps are documented
- no local heater verification results are documented

## Preventive guidance

- rerun endstop and stepper checks after any board, pin, or direction change
- verify `rotation_distance` if an axis moves significantly more or less than expected during `STEPPER_BUZZ`
- verify extruder direction separately at printing temperature
- do not move on to homing until endstop and stepper behavior is consistent

## Official references

- [Klipper Config Checks](https://www.klipper3d.org/Config_checks.html)
