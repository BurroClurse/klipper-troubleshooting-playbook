# Safe Config Patterns

## Purpose

This document defines safe documentation patterns for configuration excerpts included in this repository.

## Include

- only the smallest excerpt needed to explain a troubleshooting point
- interface mappings that are already intended for documentation
- neutral comments describing why an excerpt matters

## Exclude

- passwords or tokens
- private IP addresses unless explicitly approved
- full device identifiers unless operationally necessary
- unrelated configuration blocks that increase exposure without adding documentation value

## Recommended excerpt pattern

1. State the purpose of the excerpt.
2. Include the smallest relevant block.
3. Redact environment-specific identifiers when possible.
4. Add a short note describing the associated symptom or change.

## Review checklist

- Does this excerpt support a specific documented issue?
- Does it expose credentials, tokens, or private addressing?
- Is a shorter excerpt sufficient?
- Is the surrounding explanation factual and appropriately cautious?
