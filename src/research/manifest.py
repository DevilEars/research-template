"""Record downloads in data/raw/MANIFEST.json."""

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path


def record_download(
    url: str, path: Path, manifest_path: Path = Path("data/raw/MANIFEST.json")
) -> None:
    """Append a download record with URL, date and SHA-256."""
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    if manifest_path.exists():
        with manifest_path.open() as f:
            manifest = json.load(f)
    else:
        manifest = []
    sha256 = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest.append(
        {
            "url": url,
            "path": str(path),
            "date": datetime.now(UTC).isoformat(),
            "sha256": sha256,
        }
    )
    with manifest_path.open("w") as f:
        json.dump(manifest, f, indent=2)
