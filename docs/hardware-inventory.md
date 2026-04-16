# Hardware Inventory

## Summary

This inventory records only hardware explicitly provided in the project facts. Any omitted part number, revision detail, cable path, or power detail remains unconfirmed.

## Core platform

| Category | Documented component | Notes |
| --- | --- | --- |
| Printer | Ender 3 Pro | Base printer platform |
| Mainboard | BTT SKR Mini E3 V3.0 | Motion control board |
| Stepper drivers | TMC2209 | Present on all motion axes and extruder |
| Host | Raspberry Pi 3 A+ | Klipper host platform |

## Motion and extrusion

| Category | Documented component | Notes |
| --- | --- | --- |
| Extruder | Creality Sprite Extruder Pro | Upgrade from base configuration |
| Z-axis modification | KevinAkasam belt-driven dual Z-axis mod | Mechanical modification |

## Sensing and interface hardware

| Category | Documented component | Notes |
| --- | --- | --- |
| Input shaping accelerometer | BTT ADXL345 accelerometer | Used for input shaping calibration |
| Display | Bit Pi TFT50 V2.1 DSI + UART touchscreen | DSI and UART noted |

## Cooling and auxiliary hardware

| Category | Documented component | Notes |
| --- | --- | --- |
| Fan | Noctua NF-A4x20 5V PWM fan | PWM and tach behavior documented separately |

## Wiring notes captured

For the Noctua fan:

| Wire color | Documented function |
| --- | --- |
| Yellow | 5V |
| Black | GND |
| Blue | PWM input |
| Green | Tach output |

## Inventory gaps

- Power supply details were not provided. `Needs confirmation`
- Hotend, heater, thermistor, and bed details beyond the printer platform were not provided. `Needs confirmation`
- Storage device type for Raspberry Pi boot or SSD planning was not provided. `Needs confirmation`
- Exact touchscreen serial or USB bridge details were not provided. `Needs confirmation`
