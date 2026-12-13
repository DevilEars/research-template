"""Tests for manifest recording and numbers rendering."""

import json
from pathlib import Path

import pytest

from research.manifest import record_download
from research.numbers import render_manuscript, write_numbers


def test_manifest_records_sha256(tmp_path: Path):
    raw = tmp_path / "raw"
    raw.mkdir()
    data_file = raw / "test.dat"
    data_file.write_text("hello")
    manifest = raw / "MANIFEST.json"
    record_download("https://example.com/test.dat", data_file, manifest)
    records = json.loads(manifest.read_text())
    assert len(records) == 1
    assert records[0]["url"] == "https://example.com/test.dat"
    assert (
        records[0]["sha256"]
        == "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    )
    assert "date" in records[0]


def test_render_known_keys(tmp_path: Path):
    numbers = {"slope": 2.0, "n": 100, "r_squared": 0.99}
    numbers_path = tmp_path / "numbers.json"
    write_numbers(numbers, numbers_path)
    template = tmp_path / "template.md"
    template.write_text("Slope {{slope:.1f}}, n={{n}}.")
    output = tmp_path / "out.md"
    render_manuscript(template, numbers_path, output)
    assert output.read_text() == "Slope 2.0, n=100."


def test_render_unknown_key_raises(tmp_path: Path):
    numbers = {"slope": 2.0}
    numbers_path = tmp_path / "numbers.json"
    write_numbers(numbers, numbers_path)
    template = tmp_path / "template.md"
    template.write_text("{{unknown}}")
    output = tmp_path / "out.md"
    with pytest.raises(KeyError, match="Unknown key"):
        render_manuscript(template, numbers_path, output)
