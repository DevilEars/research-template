"""Fetch public data or skip cleanly when offline."""

from pathlib import Path

import requests

from research.manifest import record_download


def fetch(url: str, dest: Path) -> bool:
    """Download url to dest. Return True on success, False if skipped (no network)."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        dest.write_bytes(resp.content)
        record_download(url, dest)
        return True
    except requests.RequestException, OSError:
        # Skip cleanly when offline or unreachable.
        return False
