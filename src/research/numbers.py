"""Write results/numbers.json and render the manuscript."""

import json
import re
from pathlib import Path


def write_numbers(numbers: dict, path: Path = Path("results/numbers.json")) -> None:
    """Write the numbers dictionary to JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(numbers, indent=2))


def render_manuscript(
    template_path: Path = Path("paper/manuscript.template.md"),
    numbers_path: Path = Path("results/numbers.json"),
    output_path: Path = Path("paper/manuscript.md"),
) -> None:
    """Replace {{key:format}} placeholders. Raise on any unknown key."""
    numbers = json.loads(numbers_path.read_text())
    template = template_path.read_text()

    def replace(match: re.Match) -> str:
        key, fmt = match.group(1), match.group(2)
        if key not in numbers:
            raise KeyError(f"Unknown key in template: {key}")
        value = numbers[key]
        if fmt:
            return format(value, fmt)
        return str(value)

    rendered = re.sub(r"\{\{([^:}]+):?([^}]*)\}\}", replace, template)
    output_path.write_text(rendered)
