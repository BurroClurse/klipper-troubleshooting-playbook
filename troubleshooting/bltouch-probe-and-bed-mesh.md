# BLTouch, Probe Behavior, and Bed Mesh Bounds

## Summary

This guide captures the official Klipper guidance most relevant to the current BLTouch and bed mesh configuration: initial probe verification, `probe_with_touch_mode`, `stow_on_each_sample`, probe-relative mesh bounds, and zero-reference migration notes.

## Environment

| Area | Documented value |
| --- | --- |
| Probe | BLTouch |
| `probe_with_touch_mode` | `true` in sanitized config |
| `stow_on_each_sample` | `true` in sanitized config |
| Probe offsets | `x_offset: -32`, `y_offset: -40` |
| Bed mesh | Rectangular probe area with `mesh_min` and `mesh_max` configured |

## Symptoms

- `QUERY_PROBE` does not report expected state
- `G28` or `PROBE` does not stop reliably
- `BLTouch failed to verify sensor state`
- uncertainty around probe-relative `mesh_min` and `mesh_max`
- bed mesh configuration drift after upgrades

## Possible causes considered

- incorrect BLTouch wiring or pin configuration
- BLTouch clone-specific behavior
- mismatch between `probe_with_touch_mode` behavior and device capabilities
- unsafe horizontal movement if multi-probing is used without adequate clearance
- misunderstanding that `mesh_min` and `mesh_max` are relative to the probe location, not the nozzle

## What was tested

This file documents the official Klipper guidance relevant to this configuration. It is not a full local BLTouch validation record. `Needs confirmation`

High-value references preserved here:

- `BLTOUCH_DEBUG COMMAND=pin_down`
- `BLTOUCH_DEBUG COMMAND=touch_mode`
- `QUERY_PROBE`
- controlled `G28` / `PROBE` test after pin-state verification

## What changed

This repository now includes one combined reference for BLTouch behavior and bed mesh configuration so probe validation and mesh-bound interpretation are documented together.

## Result

The repository now has a clearer reference for:

- how to validate BLTouch pin and sensor behavior
- when `probe_with_touch_mode` may help
- how `stow_on_each_sample` interacts with clearance risk
- why mesh bounds must be interpreted relative to probe offsets

## Remaining uncertainty

- no local `QUERY_PROBE` output has been recorded
- no local `PROBE_ACCURACY` comparison has been documented
- no local mesh-bound recalculation from probe offsets has been documented
- whether the probe behaves like a genuine BLTouch or clone remains `Needs confirmation`

## Preventive guidance

- validate BLTouch pin state before trusting homing or probing
- if `stow_on_each_sample` is ever changed to `false`, confirm there is safe Z clearance for horizontal motion
- interpret `mesh_min` and `mesh_max` as probe coordinates, not nozzle coordinates
- when upgrading, use `zero_reference_position` rather than deprecated `relative_reference_index`

## Official references

- [Klipper BL-Touch](https://www.klipper3d.org/BLTouch.html)
- [Klipper Bed Mesh](https://www.klipper3d.org/Bed_Mesh.html)
- [Klipper Config Changes](https://www.klipper3d.org/Config_Changes.html)
