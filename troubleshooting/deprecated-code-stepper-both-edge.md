# Deprecated MCU Code / Missing `STEPPER_STEP_BOTH_EDGE`

## Summary

On startup Klipper emitted a deprecated-code warning reporting that the connected MCU was missing the `STEPPER_STEP_BOTH_EDGE` feature. The warning first surfaced on 2026-03-29 after a Klipper host upgrade and was resolved on 2026-04-19 by recompiling the MCU firmware against the matching host version and reflashing the SKR Mini E3 V3.0 via its SD card HID bootloader.

## Environment

| Area | Documented value |
| --- | --- |
| Printer | Ender 3 Pro |
| Mainboard | BTT SKR Mini E3 V3.0 |
| MCU | STM32G0B1 (stm32g0b1xx) |
| Host-to-MCU transport | UART on Pi `/dev/ttyAMA0` (GPIO 14/15) → SKR TFT header (PA2/PA3 = USART2) |
| Stepper drivers | TMC2209 on all motion axes and extruder |
| Host | Raspberry Pi 3 A+ |
| Host OS | Raspberry Pi OS 64-bit Lite |
| Control stack | Klipper, Moonraker, Mainsail, KlipperScreen |

## Symptoms

- KlipperScreen popup on every boot:

  > MCU 'mcu' has deprecated code (it is missing feature 'STEPPER_STEP_BOTH_EDGE'). Recompiling and flashing is recommended (MCU version 'v0.12.0-309-g064eee685', host version 'v0.13.0-623-gaea1bcf56').

- Popup observed repeatedly from 2026-03-29 through 2026-04-19 across multiple Klipper restarts
- Printer otherwise ran normally; no shutdown or protocol errors in `klippy.log`

## Possible causes considered

- Host-side Klipper was upgraded; MCU firmware was left behind at the version from the previous flash
- The host expected a feature flag (`STEPPER_STEP_BOTH_EDGE`) that the older MCU binary did not expose
- The warning was diagnostic only — deprecated, not removed — so the printer remained operable while the firmware drifted out of sync

## What was tested

1. Queried Moonraker `/printer/objects/query?mcu` to read `mcu_version` and `mcu_constants`:
   - MCU: `v0.12.0-309-g064eee685`
   - Host: `v0.13.0-623-gaea1bcf56`
   - `mcu_constants` did not include `STEPPER_STEP_BOTH_EDGE`
2. Scanned `klippy.log` for shutdowns or protocol errors — none present
3. Confirmed `moonraker.log` `startup_warnings: []` and `mainsail-error.log` contained only nginx-to-Moonraker boot-race entries (historical, resolved by 07:30:17 on flash day)

## What changed

The MCU firmware was recompiled to match host `v0.13.0-623` and flashed via SD card HID bootloader.

Confirmed `make menuconfig` selections for this board:

| Setting | Value |
| --- | --- |
| Micro-controller Architecture | STMicroelectronics STM32 |
| Processor model | STM32G0B1 |
| Bootloader offset | 8KiB bootloader |
| Clock Reference | 8 MHz crystal |
| Communication interface | Serial (on USART2 PA3/PA2) |
| Baud rate for serial port | 250000 |

Build verification before flashing:

```
grep -oE '"RESERVE_PINS_serial":"[^"]+"' ~/klipper/out/klipper.dict
# expected: "RESERVE_PINS_serial":"PA3,PA2"
```

Flash procedure:

1. Copy `~/klipper/out/klipper.bin` to the SD card root as `firmware.bin` (FAT32)
2. Power off printer, insert SD into slot on the SKR Mini E3 V3.0 board
3. Power on, wait ~30 seconds while the HID bootloader writes flash
4. Power cycle; the file on the SD auto-renames to `FIRMWARE.CUR` on success

## Result

- MCU version after reflash: `v0.13.0-623-gaea1bcf56` (matches host)
- `mcu_constants` now include `STEPPER_STEP_BOTH_EDGE: 1` and `STEPPER_OPTIMIZED_EDGE: 8`
- KlipperScreen deprecation popup no longer fires on boot
- `RESERVE_PINS_serial: PA3,PA2` confirmed in live MCU constants
- Printer reached `state: ready` on first boot after flash; no protocol or timing issues observed

## Remaining uncertainty

- Whether any other host features introduced between `v0.12.0` and `v0.13.0` were silently degraded during the drift period (no evidence of degradation was observed, but full regression was not measured)

## Preventive guidance

- After any Klipper host update, query Moonraker for `mcu_version` and compare to host `software_version`; reflash MCU when they diverge
- When building firmware for an SKR Mini E3 V3.0 that talks to a Pi over the TFT header (GPIO UART), select **USART2 (PA3/PA2)** — not USART1 (PA9/PA10), which is only used by the board's USB-C bridge
- Verify build output before flashing with `grep -oE '"RESERVE_PINS_serial":"[^"]+"' out/klipper.dict` — this catches the USART selection mistake before you commit an SD card cycle to it
- Retain the 8KiB bootloader offset in menuconfig so the board's HID SD-card bootloader remains available for future flashes
