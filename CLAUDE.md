# Printer rules for Claude

Approved by Tyler on 2026-12-22. These cover the real Ender 3 Pro (Klipper and
Moonraker), its files, and the slicer presets on Tyler's Mac.

## Always fine, no need to ask

- Read temperatures, settings, logs, print history and slicer presets.
- Make copies of the printer's files on the Mac.
- Test a change on the Mac without sending it to the printer.

## Ask first, every time

Approval covers only the action Tyler approved, not later ones like it.

- Change any file on the printer or any slicer preset. Show the exact lines first.
- Restart Klipper.
- Heat, home or move anything. Tyler must first confirm being near the printer and that the bed
  is clear.
- Start, pause, resume or cancel a print.
- Save new tuning values (`SAVE_CONFIG`).
- Update software or firmware, or restart or shut down the Raspberry Pi.

## Never

- Change or restart anything during a print.
- Raise temperature limits or turn off Klipper's heater safety checks.
- Delete backups, logs or print files.
- Show passwords, tokens or API keys, or put them in this Git repo.

## Every time a change is made

1. Check that the printer is idle.
2. Save a dated backup on the printer.
3. Change only what was approved.
4. Confirm that the change loaded and Klipper reports no warnings.
5. Tell Tyler what changed and how to undo it.

## Emergency stop exception

If a heater is running away, trigger an emergency stop (`M112`) without asking,
even during a print, then tell Tyler right away. This only helps while Claude is
actively checking the printer. It does not replace someone being nearby.
