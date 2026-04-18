# Sample ADXL345 Notes

## Purpose

Use this file to explain the optional accelerometer configuration used for resonance testing and input-shaping work.

## Recommended pairing

- sanitized config artifact: `configs/sanitized/adxl345.cfg`
- documentation and notes: `configs/sample-adxl345-notes.md`

## Relevant sections currently preserved

| Section | Why it may matter |
| --- | --- |
| `[mcu btt_adxl345]` | Documents the dedicated accelerometer MCU entry |
| `[adxl345]` | Documents chip-select, SPI pin mapping, and axis mapping |
| `[resonance_tester]` | Documents the configured probe point and accelerometer source |
| commented `adxl345_probe` block | Preserves optional probing pattern for future reference |

## Sanitization notes

- the accelerometer MCU serial identifier was partially redacted
- no network, token, or credential data were present in the supplied file
- the file is treated as optional calibration support rather than a permanently enabled baseline include

## Troubleshooting and workflow relevance

- supports input-shaping measurement workflow
- documents how the accelerometer is connected when in use
- helps explain why the config may be included only temporarily during calibration sessions

## Needs confirmation

- whether this file is normally included or only enabled when measurement is being performed
- whether the commented `adxl345_probe` block was ever actively used

## Status

Needs confirmation.

A sanitized `adxl345.cfg` artifact has been added to document optional measurement setup, not a permanently active baseline configuration.
