# Sample Mainsail Notes

## Purpose

Use this file to explain the role of `mainsail.cfg` as a client macro definitions file and to document any relevant customization decisions.

## Recommended pairing

- sanitized config artifact: `configs/sanitized/mainsail.cfg`
- documentation and notes: `configs/sample-mainsail-notes.md`

## Relevant sections currently preserved

| Section or macro group | Why it may matter |
| --- | --- |
| `_CLIENT_VARIABLE` template | Documents configurable pause, cancel, and resume behavior |
| `CANCEL_PRINT`, `PAUSE`, `RESUME` | Documents Mainsail client print-control behavior |
| `SET_PAUSE_NEXT_LAYER`, `SET_PAUSE_AT_LAYER`, `SET_PRINT_STATS_INFO` | Documents pause-at-layer workflow support |
| internal helper macros | Documents park, retract, extrude, and movement helper logic |

## Sanitization notes

- no private URLs, tokens, credentials, or host identifiers were present in the supplied file
- the file appears to be largely standard client macro content rather than a heavily customized local config

## Troubleshooting and workflow relevance

- pause and resume behavior affects print recovery workflow
- cancel behavior affects how heaters, motion, and park behavior are handled during interruption
- helper macros may matter when documenting controlled toolhead movement during pauses and cancels

## Needs confirmation

- whether the supplied file represents the final local `mainsail.cfg` in full
- whether any local overrides exist elsewhere in the config stack

## Status

Needs confirmation.

A sanitized `mainsail.cfg` artifact has been added, but the level of local customization relative to the standard client macro file remains `Needs confirmation`.
