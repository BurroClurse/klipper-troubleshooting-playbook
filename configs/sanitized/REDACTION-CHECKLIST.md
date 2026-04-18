# Config Redaction Checklist

Use this checklist before committing any sanitized configuration file in this folder.

## Remove or redact in all files

- passwords
- API keys
- tokens
- private IP addresses unless explicitly approved
- private URLs
- personally identifying hostnames
- comments that reveal private environment details

## `printer.cfg`

Review and sanitize:

- serial or USB device paths if you do not want them exposed
- MCU identifiers that are more specific than necessary
- comments containing machine-specific notes that are not documentation-relevant

Keep if useful:

- motion settings
- pressure advance
- input shaping values
- fan and pin mappings that support documented troubleshooting

## `macros.cfg`

Review and sanitize:

- macros containing private paths
- URLs or webhook targets
- hostnames
- comments that expose private environment details

Keep if useful:

- macros that demonstrate workflow design
- macros tied to documented troubleshooting or printer operation

## `klipperscreen.conf`

Review and sanitize:

- host references
- local service addresses
- device-specific comments that identify a private environment

Keep if useful:

- touchscreen-related settings that support documented integration notes

## `moonraker.conf`

Review and sanitize:

- trusted client addresses
- private network ranges
- tokens, secrets, or API-related values
- update-manager endpoints if they expose private infrastructure
- webcam or stream URLs

Keep if useful:

- general service structure
- sections that support documented troubleshooting or host integration notes

## `mainsail.cfg`

Review and sanitize:

- host references
- local addresses
- comments that reveal private environment details

Keep if useful:

- general UI-related settings if they help explain the setup

## Final check

- Does the file still explain a documented troubleshooting or setup topic?
- Is any private network or credential data still present?
- Is any retained comment unnecessarily revealing?
- Would a reviewer understand why this config matters?
