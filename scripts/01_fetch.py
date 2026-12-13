#!/usr/bin/env python3
"""01_fetch.py — thin wrapper around research.fetch."""

from pathlib import Path

from research.config import load_config
from research.fetch import fetch


def main() -> None:
    cfg = load_config()
    for ds in cfg.get("datasets", []):
        url = ds["url"]
        dest = Path("data/raw") / f"{ds['name']}.dat"
        if fetch(url, dest):
            print(f"Fetched {ds['name']}")
        else:
            print(f"Skipped {ds['name']} (no network or unreachable)")


if __name__ == "__main__":
    main()
