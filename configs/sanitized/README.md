# Sanitized Config Files

This folder is reserved for sanitized configuration artifacts referenced by the documentation in this repository.

## Intended contents

- `printer.cfg`
- `macros.cfg`
- `klipperscreen.conf`
- `moonraker.conf`
- `mainsail.cfg`
- `adxl345.cfg` for optional calibration use

## Rules

- remove passwords, tokens, private URLs, and private IP addresses unless explicitly approved
- remove personally identifying hostnames where possible
- keep only the configuration that is necessary for portfolio-safe documentation
- add comments only when they help explain a redaction or an important assumption

## Status

This folder now contains sanitized configuration artifacts and supporting notes.

Some files still retain `Needs confirmation` markers where:

- the supplied content was partial
- a macro body was abbreviated
- an optional calibration file is not always enabled
- a documented repo summary differs from the supplied source config
