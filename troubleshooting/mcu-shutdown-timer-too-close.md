# MCU Shutdown: Timer Too Close

## Summary

An intermittent `MCU shutdown: timer too close` condition was documented during prints on an Ender 3 Pro running a Klipper-based stack. The issue is recorded here as an unresolved or partially resolved runtime stability problem because no final root cause, corrective command history, or final verification data was provided.

## Environment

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
| Input shaping | Enabled and calibrated to 4250 mm/s² |
| Max velocity | 165 mm/s |
| Acceleration | 4250 mm/s² |
| Pressure advance | 0.045 |
| Pressure advance smooth time | 0.04 s |
| Square corner velocity | 2.5 mm/s |
| Min cruise ratio | 50% |

## Symptoms

- intermittent `MCU shutdown: timer too close` during prints
- runtime failure occurred under active print conditions rather than as a static configuration warning
- exact triggering model, layer, elapsed time, and recovery pattern were not provided. `Needs confirmation`

## Operational significance

This issue is important because it intersects motion settings, host behavior, and print execution state. In a portfolio context, it is a useful example of why unresolved incidents should still be documented with clear evidence boundaries.

## Possible causes considered

- motion and host timing limits under the documented print settings
- host-side contention or communication instability
- interaction between configuration complexity and runtime scheduling

Specific cause analysis notes were not provided. `Needs confirmation`

## What was tested

Needs confirmation.

No step-by-step diagnostic sequence, command history, log excerpt, or controlled comparison set was provided in the source facts.

## What changed

Needs confirmation.

The documented facts describe the operating environment and issue presence, but they do not identify a confirmed corrective change specific to this issue.

## Result

The issue remains documented as an intermittent print stability concern. A final remediation outcome cannot be stated from the supplied information.

## Remaining uncertainty

- whether the issue was fully resolved
- whether the issue correlated with specific models, speeds, or acceleration profiles
- whether host storage, networking, or peripheral integrations contributed
- whether any firmware or software update changed the behavior

## Preventive guidance

- preserve sanitized log excerpts before changing multiple variables
- record the exact print profile in use when the failure occurs
- isolate host, network, and motion-setting changes instead of changing them together
- treat any final root-cause statement as unconfirmed until supported by repeatable evidence
