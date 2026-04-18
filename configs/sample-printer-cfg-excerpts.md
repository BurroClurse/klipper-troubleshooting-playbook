# Sample Printer CFG Excerpts

## Purpose

Use this file to explain the most relevant `printer.cfg` excerpts, not to store the full configuration.

## Recommended pairing

- sanitized config artifact: `configs/sanitized/printer.cfg`
- documentation and excerpt notes: `configs/sample-printer-cfg-excerpts.md`

## What to include here

- the specific section or setting being discussed
- why it matters to the documented issue or behavior
- what was redacted
- any related uncertainty marked as `Needs confirmation`

## What not to include here

- the full unannotated configuration
- secrets, tokens, or private network details
- unrelated blocks that do not support a documented troubleshooting point

## Current sanitized artifact

- sanitized config artifact: `configs/sanitized/printer.cfg`
- related optional calibration artifact: `configs/sanitized/adxl345.cfg`

## Relevant sections currently preserved

| Section | Why it may matter |
| --- | --- |
| `[mcu]` | Documents UART-based host-to-board connection pattern |
| `[printer]` | Documents motion limits relevant to print behavior |
| `[input_shaper]` | Documents shaping configuration relevant to tuning notes |
| `[bltouch]`, `[safe_z_home]`, `[bed_mesh]` | Documents probing and mesh workflow |
| Stepper and TMC sections | Documents board mapping and driver configuration structure |
| `[extruder]` | Documents active extruder settings and pressure advance |
| Heater and fan sections | Documents thermal and cooling configuration structure |

## Optional calibration note

An optional ADXL configuration artifact is also included at `configs/sanitized/adxl345.cfg`.

Use it to document occasional input-shaping measurement setup rather than presenting it as a permanently enabled baseline include.

## Sanitization notes

- optional commented-out examples were removed where they did not improve portfolio value
- the auto-generated `SAVE_CONFIG` block was omitted to avoid overloading the file with calibration history
- no tokens, secrets, or private network details were present in the supplied config

## Needs confirmation

- the source config contains motion values that differ from some earlier repository summary values
- the source config comment references host UART setup details that should stay aligned with the system documentation
- the final source-of-truth values for acceleration and square-corner velocity should be confirmed before presenting them as definitive
- the ADXL configuration is treated as occasional-use calibration support rather than a continuously active printer baseline

## Status

Needs confirmation.

A sanitized `printer.cfg` artifact has been added, but the final source-of-truth interpretation for all motion settings still requires confirmation.
