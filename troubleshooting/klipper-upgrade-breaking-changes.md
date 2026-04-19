# Klipper Upgrade Breaking Changes

## Summary

This guide tracks the official Klipper `Config_Changes` items most likely to affect the current documented configuration set. It should be reviewed before updating Klipper or reusing older config snippets.

## Environment

| Area | Relevant documented state |
| --- | --- |
| Input shaper | current sanitized config uses `ei` on X and `mzv` on Y |
| Bed mesh | current sanitized config uses `mesh_min`, `mesh_max`, and profile loading |
| Motion control | current macros and configs reference modern velocity-limit fields |
| Optional ADXL workflow | current repo uses a separate optional `adxl345.cfg` |

## Symptoms

- a previously valid config no longer loads
- a command or parameter is removed after upgrade
- resonance or shaper behavior changes after upgrade
- bed mesh examples copied from older configs stop working

## Possible causes considered

- deprecated config options were removed
- older macro patterns use removed parameters
- shaper definitions changed
- resonance-testing behavior changed
- probe console output changed

## What was tested

This file is a source-backed upgrade watchlist derived from Klipper's official `Config_Changes` documentation. It is not a local upgrade log. `Needs confirmation`

## What changed

The following official changes are the most relevant additions for this repo:

| Date | Official change | Why it matters here |
| --- | --- | --- |
| 20250916 | EI, 2HUMP_EI, and 3HUMP_EI definitions updated | current config uses `ei` on X, so recalibration should be considered |
| 20250811 and 20240313 | `max_accel_to_decel` / `ACCEL_TO_DECEL` removed in favor of `minimum_cruise_ratio` | this repo already references `minimum_cruise_ratio`; older snippets should not be reintroduced |
| 20241203 | resonance test changed to include slow sweeping moves | ADXL `probe_points` now need XY clearance around the test point |
| 20241112 | `TEST_RESONANCES` / `SHAPER_CALIBRATE` require full chip names in `CHIPS=` | relevant if multi-chip or secondary-MCU measurement workflows are added |
| 20240415 | `[virtual_sdcard] on_error_gcode` now has a default | this repo explicitly sets `on_error_gcode`, so behavior is clearer and less upgrade-sensitive |
| 20240215 and 20230619 | `relative_reference_index` removed in favor of `zero_reference_position` | relevant to any older bed mesh examples or imported configs |
| 20260109 | probe console output changed to include configured offsets in reported values | relevant when interpreting future `PROBE` or `PROBE_ACCURACY` output |

## Result

The repository now has a dedicated upgrade watchlist tied to the current documented config themes instead of relying on generic Klipper release awareness.

## Remaining uncertainty

- no specific local upgrade date or target version was provided
- no local pre-upgrade and post-upgrade comparison log was provided
- future breaking changes beyond the current review will require periodic updates

## Preventive guidance

- review `Config_Changes` before changing Klipper versions
- do not reintroduce deprecated mesh or velocity-limit parameters from older snippets
- re-check input shaper methodology when EI-based settings are in use
- treat copied legacy examples as upgrade-sensitive until they are compared against current docs

## Official references

- [Klipper Config Changes](https://www.klipper3d.org/Config_Changes.html)
