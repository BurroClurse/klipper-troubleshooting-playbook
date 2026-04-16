# PWM Fan Control: Noctua NF-A4x20 5V

## Summary

This record captures the documented fan integration notes for a Noctua NF-A4x20 5V PWM fan connected to the Raspberry Pi host environment.

## Environment

| Area | Documented value |
| --- | --- |
| Host | Raspberry Pi 3 A+ |
| Fan | Noctua NF-A4x20 5V PWM fan |
| PWM interface | GPIO 18 used for PWM fan control |

## Symptoms

- PWM fan control integration was a documented setup topic
- exact control issue, if any, was not provided. `Needs confirmation`

## Possible causes considered

- signal compatibility between host PWM output and fan control requirements
- wiring correctness for power, ground, PWM input, and tach output
- control method requirements for stable fan response

## What was tested

Needs confirmation.

No confirmed wiring validation procedure, oscilloscope data, control script, or final command set was provided.

## What changed

The documented notes establish the following electrical assumptions:

- yellow = 5V
- black = GND
- blue = PWM input
- green = tach output
- requires 25 kHz open-collector PWM drive

## Result

The repository currently preserves interface and wiring facts only. Final implementation detail and observed control behavior remain unconfirmed.

## Remaining uncertainty

- exact drive circuit used to satisfy open-collector requirements
- whether tach feedback was captured or used
- final control method used in production

## Preventive guidance

- document fan signal requirements before connecting directly to GPIO
- validate wiring and control assumptions separately
- preserve sanitized wiring notes with each electrical integration change
