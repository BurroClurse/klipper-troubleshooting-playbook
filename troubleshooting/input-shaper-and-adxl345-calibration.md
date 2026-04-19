# Input Shaper and ADXL345 Calibration

## Summary

This guide records the official Klipper documentation most relevant to the optional ADXL345 workflow and the current input-shaper configuration. It is intended to document measurement prerequisites, separate-file ADXL usage, shaper selection, and upgrade-sensitive changes.

## Environment

| Area | Documented value |
| --- | --- |
| Input shaping hardware | BTT ADXL345 accelerometer |
| Current optional config artifact | `configs/sanitized/adxl345.cfg` |
| Current input shaper values in sanitized config | `shaper_type_x: ei`, `shaper_freq_x: 45.8`, `shaper_type_y: mzv`, `shaper_freq_y: 42.8` |

## Symptoms

- uncertainty about whether current shaper values remain valid after upgrades or hardware changes
- need to reconnect the accelerometer only when measuring
- uncertainty around resonance-test software prerequisites
- inconsistent interpretation of EI versus MZV selection

## Possible causes considered

- shaper values were measured under a prior configuration state
- hardware changes altered the resonance behavior
- the ADXL345 is not always connected, so the config must be managed intentionally
- Klipper changed the resonance test behavior and EI definition in later releases

## What was tested

This file captures the official Klipper measurement and compensation workflow relevant to the documented setup. It is not a full local recalibration record. `Needs confirmation`

High-value official points preserved here:

- resonance measurements and shaper auto-calibration require extra Python dependencies
- for a Pico-based accelerometer MCU, Klipper documents placing the accelerometer config in a separate file and including it only when needed
- the official ADXL345 example uses a `probe_points` value slightly above the center of the bed
- MZV and EI are both documented as reasonable starting points, with EI causing more smoothing

## What changed

This repository now includes a dedicated calibration-methodology note that explains why the optional `adxl345.cfg` can remain separate from the main baseline config.

## Result

The repository now better explains:

- why the ADXL config can be temporary
- why input-shaper values should be treated as calibration outputs, not static truths
- why EI-based values deserve review after Klipper upgrades

## Remaining uncertainty

- no local resonance graphs or calibration output were included
- no local shaper-comparison prints were included
- the current EI and MZV values remain `Needs confirmation` as long-term source-of-truth settings

## Preventive guidance

- re-measure ringing frequencies after meaningful toolhead, belt, rigidity, or bed-mass changes
- if the ADXL config is kept in a separate file, explicitly include it only when the accelerometer is connected
- review EI-based settings after Klipper upgrades because EI definitions changed in 2025
- confirm XY clearance around `probe_points` because later Klipper resonance tests include sweeping moves

## Official references

- [Klipper Measuring Resonances](https://www.klipper3d.org/Measuring_Resonances.html)
- [Klipper Resonance Compensation](https://www.klipper3d.org/Resonance_Compensation.html)
- [Klipper Config Changes](https://www.klipper3d.org/Config_Changes.html)
