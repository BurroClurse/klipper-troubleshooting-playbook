# Sample Macros Notes

## Purpose

Use this file to explain the relevant parts of `macros.cfg`, not to store an unreviewed production macro set.

## Recommended pairing

- sanitized config artifact: `configs/sanitized/macros.cfg`
- documentation and notes: `configs/sample-macros-notes.md`

## Relevant sections currently preserved

| Macro | Why it may matter |
| --- | --- |
| `TEST_SPEED` | Documents speed and acceleration testing workflow structure |
| `SHUTDOWN` and `REBOOT` | Documents host-control macro pattern |
| `PRINT_START` | Documents preheat, mesh load, wipe, and prime sequence |
| `PRINT_END` | Documents end-of-print shutdown and park sequence |

## Sanitization notes

- no private paths, URLs, tokens, or hostnames were present in the supplied macro set
- the supplied `TEST_SPEED` macro body was abbreviated and remains incomplete
- comments were kept only where they help explain sequencing or limitations

## Troubleshooting and workflow relevance

- `TEST_SPEED` is relevant to motion-limit testing and tuning workflow
- `PRINT_START` is relevant to first-layer preparation and repeatable print startup behavior
- `PRINT_END` is relevant to controlled print shutdown and park behavior

## Needs confirmation

- the omitted `TEST_SPEED` pattern moves need to be restored before that macro should be treated as fully runnable
- no full macro library beyond the supplied snippet was reviewed

## Status

Needs confirmation.

A sanitized `macros.cfg` artifact has been added, but at least one macro remains intentionally marked incomplete because the supplied source excerpt was abbreviated.
