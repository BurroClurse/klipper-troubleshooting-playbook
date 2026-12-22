#!/usr/bin/env python3
"""Moonraker MCP server — read-only tools for Klipper config/state inspection.

Exposes four tools over MCP (stdio transport):
  - list_config_files: enumerate files under Moonraker's config root
  - get_config_file:   fetch one config file's raw contents
  - get_live_state:    resolved effective config (post-include, post-SAVE_CONFIG)
  - get_printer_status: snapshot of selected printer objects

Env vars:
  PI_HOST (printer address, default localhost), PORT (default 7125)

Run:  uv run scripts/moonraker_mcp.py   (or: python scripts/moonraker_mcp.py)
Register with Claude Code via
`claude mcp add moonraker -e PI_HOST=<printer address> -- python <path>`.
"""

from __future__ import annotations

import os
from typing import Any
from urllib.parse import quote

import httpx
from mcp.server.fastmcp import FastMCP

PI_HOST = os.environ.get("PI_HOST", "localhost")
PORT = os.environ.get("PORT", "7125")
BASE = f"http://{PI_HOST}:{PORT}"
TIMEOUT = httpx.Timeout(connect=5.0, read=15.0, write=5.0, pool=5.0)

mcp = FastMCP("moonraker")


def _get(path: str, **params: Any) -> httpx.Response:
    with httpx.Client(timeout=TIMEOUT) as client:
        r = client.get(f"{BASE}{path}", params=params or None)
    r.raise_for_status()
    return r


@mcp.tool()
def list_config_files() -> list[dict]:
    """List all files under Moonraker's `config` root (printer.cfg, macros.cfg, etc.)."""
    data = _get("/server/files/list", root="config").json()
    return data.get("result", [])


@mcp.tool()
def get_config_file(filename: str) -> str:
    """Fetch raw contents of a config file (e.g. 'printer.cfg', 'moonraker.conf')."""
    # Reject anything that could steer the request outside the config folder.
    parts = filename.split("/")
    if "\\" in filename or any(p in ("", ".", "..") for p in parts):
        raise ValueError("invalid config filename")
    return _get(f"/server/files/config/{quote(filename, safe='/')}").text


@mcp.tool()
def get_live_state() -> dict:
    """Resolved effective config after includes and SAVE_CONFIG — the truth Klipper is running."""
    return _get("/printer/objects/query", configfile="").json().get("result", {})


@mcp.tool()
def get_printer_status() -> dict:
    """Snapshot of extruder, heater_bed, toolhead, print_stats, virtual_sdcard, idle_timeout."""
    objects = "extruder&heater_bed&toolhead&print_stats&virtual_sdcard&idle_timeout"
    r = _get(f"/printer/objects/query?{objects}")
    return r.json().get("result", {})


if __name__ == "__main__":
    mcp.run()
