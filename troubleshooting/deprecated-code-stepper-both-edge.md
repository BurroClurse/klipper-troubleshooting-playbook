# Deprecated MCU Code / Missing `STEPPER_STEP_BOTH_EDGE`

## Summary

A warning was documented regarding deprecated MCU code and a missing `STEPPER_STEP_BOTH_EDGE` feature. The available project facts do not include the full warning text, version context, or final remediation path.

## Environment

| Area | Documented value |
| --- | --- |
| Printer | Ender 3 Pro |
| Mainboard | BTT SKR Mini E3 V3.0 |
| Stepper drivers | TMC2209 on all motion axes and extruder |
| Host | Raspberry Pi 3 A+ |
| Host OS | Raspberry Pi OS 64-bit Lite |
| Control stack | Klipper, Moonraker, Fluidd |

## Symptoms

- warning about deprecated MCU code
- warning references missing feature `STEPPER_STEP_BOTH_EDGE`
- exact log message and timing were not provided. `Needs confirmation`

## Possible causes considered

Needs confirmation.

Detailed cause analysis was not provided. Future review should compare host and MCU feature expectations, configuration compatibility, and any relevant update history.

## What was tested

Needs confirmation.

No confirmed diagnostic or remediation sequence was provided.

## What changed

Needs confirmation.

No confirmed configuration or software change was supplied for this warning.

## Result

The warning is documented as a tracked compatibility or feature-alignment concern. No final outcome can be stated from the supplied information.

## Remaining uncertainty

- exact warning text
- affected component version context
- whether the warning was informational only or operationally significant
- whether a later update removed the warning

## Preventive guidance

- capture the complete warning text before making changes
- document host-side and MCU-side version context together
- record whether a warning affects runtime behavior or only startup diagnostics
