# Lessons Learned

## Summary

This document captures reusable documentation and troubleshooting lessons supported by the supplied project facts.

## Reusable lessons

### 1. Capture environment state before interpreting symptoms

Printer behavior, host behavior, and network behavior intersect in this platform. Hardware inventory, host OS, control stack, and interface usage should be documented before attempting root-cause claims.

### 2. Separate confirmed changes from possible causes

The supplied issue set includes symptoms, warnings, and some stabilization actions, but not every final outcome. Marking uncertainty explicitly prevents accidental overstatement and preserves documentation credibility.

### 3. Treat host networking as part of print infrastructure

Wi-Fi band selection, BSSID pinning, power management behavior, MAC randomization, and profile hygiene should be documented as part of the host environment, not as incidental setup detail.

### 4. Peripheral integrations should document electrical assumptions

The PWM fan notes show why wire mapping and control method requirements must be recorded. Interface documentation should capture signal expectations, not only device names.

### 5. Keep configuration examples sanitized and minimal

For portfolio-oriented documentation, excerpts should show pattern and reasoning without exposing private addresses, credentials, or environment-specific identifiers.

### 6. Match `make menuconfig` UART to physical wiring, not the common default

During the 2026-04-19 MCU reflash, the first build selected the wrong UART peripheral (USART1 PA9/PA10 — the SKR Mini E3 V3.0's USB-C bridge). The printer uses a Pi GPIO-to-TFT-header UART connection, which on the V3.0 board is wired to USART2 (PA3/PA2). The resulting firmware flashed cleanly but produced `mcu 'mcu': Unable to connect` because the Pi was talking into a pin no one was listening on.

Lessons:

- Before selecting `Communication interface`, trace which physical header the host is cabled to on the target board. Board USB-C ports, TFT headers, and exposed UART headers frequently map to different STM32 USART peripherals.
- Read `RESERVE_PINS_serial` out of the previous working MCU constants (via `printer/objects/query?mcu`) before rebuilding — it confirms which pins the last good firmware expected.
- Pre-flash verification with `grep -oE '"RESERVE_PINS_serial":"[^"]+"' out/klipper.dict` catches UART mis-selection in two seconds and prevents a wasted flash cycle.

### 7. Host and MCU Klipper versions should be refreshed as a pair

The `STEPPER_STEP_BOTH_EDGE` deprecation warning surfaced because only the host side was updated; the MCU kept running a firmware that predated the feature flag. The printer continued to operate, but the diagnostic is an early signal that a later host update may convert the warning into a hard incompatibility. After any `moonraker update` touching Klipper, query the MCU version via Moonraker and reflash when it diverges.

## Gaps to address later

- A final chronology of changes was not provided. `Needs confirmation`
- Version-specific conclusions were not provided. `Needs confirmation`
- Measured before and after evidence was not provided. `Needs confirmation`
