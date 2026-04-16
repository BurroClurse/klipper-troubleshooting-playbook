# Wiring Notes

## Summary

This document records wiring-relevant facts that were explicitly provided. It is not a complete wiring diagram.

## Raspberry Pi interface notes

| Interface | Documented note |
| --- | --- |
| GPIO 18 | Used for PWM fan control |
| GPIO 14 and GPIO 15 | UART |
| I2C | Enabled |
| SPI | Enabled |

## Fan wiring notes

| Wire color | Documented function |
| --- | --- |
| Yellow | 5V |
| Black | GND |
| Blue | PWM input |
| Green | Tach output |

Additional documented behavior note:

- requires 25 kHz open-collector PWM drive

## Touchscreen wiring notes

- Display identified as Bit Pi TFT50 V2.1 DSI + UART touchscreen
- DSI and UART are both relevant to the documented setup topic
- Exact cable routing and header mapping were not provided. `Needs confirmation`

## Limits

- This file does not claim a complete pinout.
- This file does not claim a validated final wiring implementation where that detail was not provided.
