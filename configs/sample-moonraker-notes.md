# Sample Moonraker Notes

## Purpose

Use this file to explain the relevant parts of `moonraker.conf` and any related service notes, not to hold the full raw configuration.

## Recommended pairing

- sanitized config artifact: `configs/sanitized/moonraker.conf`
- documentation and notes: `configs/sample-moonraker-notes.md`

## What to include here

- the relevant Moonraker section or setting
- why it mattered to a documented troubleshooting or integration topic
- what was redacted from the sanitized config
- any service-level note that helps explain the setup

## What not to include here

- a full unannotated `moonraker.conf`
- tokens, secrets, private URLs, or private IP addresses
- unrelated settings that do not support a documented topic

## Current sanitized artifact

- sanitized config artifact: `configs/sanitized/moonraker.conf`

## Relevant sections currently preserved

| Section | Why it may matter |
| --- | --- |
| `[server]` | Documents host binding, port, upload limit, and Klippy socket path |
| `[file_manager]` | Documents object processing state |
| `[authorization]` | Documents allowed CORS domains and trusted-client structure |
| `[announcements]` | Shows Mainsail announcement subscription |
| `[update_manager]` and related entries | Shows update sources and managed components |
| `[update_manager KlipperScreen]` | Shows KlipperScreen update configuration |

## Sanitization notes

- private LAN client addresses were redacted from `trusted_clients`
- private subnet entries were redacted where they reflected the local environment
- localhost entries were retained
- no tokens or secrets were present in the supplied file

## Troubleshooting relevance

- host binding and trusted-client structure may matter for host access behavior
- update-manager sections may matter when documenting host-side maintenance patterns
- direct issue-to-setting mapping was not supplied. `Needs confirmation`

## Status

Needs confirmation.

A sanitized Moonraker configuration artifact has been added, but the specific troubleshooting sections to annotate in more detail remain `Needs confirmation`.
