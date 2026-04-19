# TMC2209 UART Bus

## Summary

This guide documents the highest-value TMC2209 UART troubleshooting topics for the current platform: driver communication failures, shared-bus considerations, current settings, and driver-state validation.

## Environment

| Area | Documented value |
| --- | --- |
| Mainboard | BTT SKR Mini E3 V3.0 |
| Drivers | TMC2209 on X, Y, Z, and extruder |
| Shared UART bus pattern | `uart_pin: PC11`, `tx_pin: PC10` with per-driver `uart_address` values |

## Symptoms

- `Unable to read tmc uart 'stepper_x' register IFCNT` errors
- inconsistent driver communication after flashing or reconfiguration
- current-related thermal shutdowns or reduced torque
- subtle motion changes when current transitions occur

## Possible causes considered

- motor power not present during UART communication attempts
- incorrect UART pin configuration
- incorrect `uart_address` configuration on a shared bus
- stale driver state after first flash
- overly aggressive current settings
- use of `hold_current` where it introduces unwanted movement artifacts

## What was tested

This file captures an official troubleshooting path derived from Klipper's TMC driver documentation. It is not a complete local incident log. `Needs confirmation`

High-value checks:

- confirm motor power is enabled before diagnosing UART communication
- if IFCNT errors appear immediately after first flash, fully remove printer power for several seconds, including USB and main power
- verify the shared UART pin settings and each driver's `uart_address`
- use `DUMP_TMC` to inspect reported driver fields during diagnosis

## What changed

This repository now includes a TMC-specific guide tied directly to the documented shared-UART configuration pattern visible in the sanitized `printer.cfg`.

## Result

The repository now has a source-backed troubleshooting path for IFCNT communication errors and shared-UART driver review.

## Remaining uncertainty

- no local IFCNT error log excerpt has been added yet
- no local `DUMP_TMC` output has been documented yet
- driver-state changes after flashing were not logged locally

## Preventive guidance

- keep per-driver `uart_address` values documented and unambiguous
- use `DUMP_TMC` when communication or current behavior is unclear
- prefer not to use `hold_current` unless there is a specific need and the side effects are understood
- treat stealthChop decisions cautiously on performance-sensitive axes and pressure-advance use cases

## Official references

- [Klipper TMC Drivers](https://www.klipper3d.org/TMC_Drivers.html)
