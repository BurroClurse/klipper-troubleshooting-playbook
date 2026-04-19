# System Architecture

## Summary

This diagram captures only the platform relationships explicitly supported by the supplied project facts.

```mermaid
flowchart LR
    A["Ender 3 Pro"] --> B["BTT SKR Mini E3 V3.0"]
    B --> C["TMC2209 Drivers"]
    D["Raspberry Pi 3 A+"] --> E["Klipper"]
    D --> F["Moonraker"]
    D --> G["Mainsail"]
    D --> K2["KlipperScreen"]
    D --> H["Bit Pi TFT50 V2.1 DSI + UART"]
    D --> I["Noctua NF-A4x20 5V PWM Fan"]
    D --> J["BTT ADXL345 Accelerometer"]
    K["Network Infrastructure"] --> D
```

## Notes

- The host platform is documented as Raspberry Pi OS 64-bit Lite.
- UART is documented on GPIO 14 and GPIO 15.
- GPIO 18 is documented for PWM fan control.
- I2C and SPI are documented as enabled.

## Gaps

- Exact transport links between all components were not fully specified. `Needs confirmation`
- Exact accelerometer connection details were not provided. `Needs confirmation`
- Exact board-to-host connection path was not provided. `Needs confirmation`
