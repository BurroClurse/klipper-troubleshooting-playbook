# Bootloader and Flashing Notes

## Summary

This guide documents the confirmed firmware-flash procedure for the BTT SKR Mini E3 V3.0 used on this printer, plus the official Klipper bootloader references the procedure is grounded in. It was validated during the 2026-04-19 MCU reflash that resolved the `STEPPER_STEP_BOTH_EDGE` deprecation warning.

## Environment

| Area | Documented value |
| --- | --- |
| Mainboard | BTT SKR Mini E3 V3.0 |
| MCU | STM32G0B1 (stm32g0b1xx) |
| Stock bootloader | HID SD card bootloader at flash offset 0 (occupies first 8 KiB) |
| Host-to-board connection | Physical UART: Pi GPIO 14/15 → SKR TFT header (PA2/PA3 = USART2) |
| `restart_method` | `command` in sanitized `printer.cfg` |

## Symptoms this guide addresses

- uncertainty about how to flash new firmware when the Pi communicates with the MCU over UART (not USB)
- uncertainty about which `make menuconfig` interface to pick for this specific physical wiring
- uncertainty about whether the SD card flash path or DFU path should be used

## Possible causes considered

- confusion between USB-CDC serial and physical UART serial bootloader-entry methods
- board-specific flash method not documented in the repo prior to this entry
- USART1 (PA9/PA10, used by the SKR's USB-C bridge) vs USART2 (PA3/PA2, used by the TFT header) is easy to mis-select in menuconfig and the symptom is a silent post-flash `Unable to connect` — see **Lessons Learned** and the preventive guidance below

## What was tested

The following procedure was executed end-to-end on 2026-04-19 and verified by reading `mcu_constants` from Moonraker after the flash.

### Build the firmware on the Pi

```
ssh rasty@<pi-host>
cd ~/klipper
make menuconfig
```

Confirmed menuconfig settings for this board and wiring:

| Setting | Value |
| --- | --- |
| Micro-controller Architecture | STMicroelectronics STM32 |
| Processor model | STM32G0B1 |
| Bootloader offset | 8KiB bootloader |
| Clock Reference | 8 MHz crystal |
| Communication interface | Serial (on USART2 PA3/PA2) |
| Baud rate for serial port | 250000 |

Then:

```
make clean
make
```

Verify the build targets the correct UART pins before flashing:

```
grep -oE '"RESERVE_PINS_serial":"[^"]+"' ~/klipper/out/klipper.dict
# expected: "RESERVE_PINS_serial":"PA3,PA2"
```

### Flash via SD card (confirmed path for this board)

1. Copy `~/klipper/out/klipper.bin` to the SD card root as `firmware.bin` (FAT32 filesystem). Filename must be lowercase `firmware.bin`.
2. Safely eject the card.
3. Power the printer completely off.
4. Insert the SD into the slot on the SKR Mini E3 V3.0 board (not any front-panel SD slot the printer case may have).
5. Power on, wait ~30 seconds. No LED or beep signals completion.
6. Power off.
7. Optional verification: put SD in another machine and confirm the file has been auto-renamed to `FIRMWARE.CUR`. The rename is the bootloader's signal that the flash succeeded.

### Post-flash verification

```
# Check MCU connected at matching version
curl -s http://<pi-host>:7125/printer/info | jq .result.state
# expect: "ready"

curl -s "http://<pi-host>:7125/printer/objects/query?mcu" \
  | jq '.result.status.mcu | {mcu_version, reserved: .mcu_constants.RESERVE_PINS_serial, step_both_edge: .mcu_constants.STEPPER_STEP_BOTH_EDGE}'
# expect: mcu_version matches host software_version
# expect: reserved == "PA3,PA2"
# expect: step_both_edge == 1
```

## What changed

The repository now preserves:

- a board-specific, confirmed flash procedure rather than generic bootloader commentary
- the exact menuconfig selection set that matches this wiring
- pre-flash and post-flash verification commands
- the distinction between USART1 (USB-C bridge, not used here) and USART2 (TFT header UART, used here)

## Result

- Flash procedure validated end-to-end on 2026-04-19
- MCU firmware updated from `v0.12.0-309-g064eee685` → `v0.13.0-623-gaea1bcf56`
- `STEPPER_STEP_BOTH_EDGE` feature flag now present in MCU constants
- HID SD card bootloader remains intact (8KiB offset preserved) and available for future flashes

## Remaining uncertainty

- DFU flashing over the USB-C port was not attempted or validated; it is technically possible on STM32G0B1 (`0483:df11`) but would require either a `No bootloader` build that overwrites the HID bootloader, or a manual `dfu-util` offset command — neither was tested here
- Recovery path if the HID SD bootloader ever becomes corrupted is not documented in this repo

## Preventive guidance

- When the Pi talks to the MCU over the TFT header UART, the `Communication interface` in menuconfig must be `Serial (on USART2 PA3/PA2)`. USART1 (PA9/PA10) is a different header wired to the USB-C bridge and will result in a post-flash `mcu 'mcu': Unable to connect` error.
- Always run the `grep RESERVE_PINS_serial` check on `klipper.dict` before copying the binary to the SD card. It takes two seconds and catches the mis-selection without burning a power-cycle.
- Keep the 8KiB bootloader offset in menuconfig. Overwriting the HID bootloader with a `No bootloader` build loses the SD-card flash option permanently and forces all future flashes to go through DFU.
- Retain a known-good SD card formatted FAT32 with nothing on it except the firmware file. Odd filesystems and leftover files have been known to interfere with HID bootloaders on budget boards.

## Official references

- [Klipper Bootloaders](https://www.klipper3d.org/Bootloaders.html)
- [Klipper Bootloader Entry](https://www.klipper3d.org/Bootloader_Entry.html)
- [Klipper SKR Mini E3 guide](https://www.klipper3d.org/SKR_Mini_E3.html)
