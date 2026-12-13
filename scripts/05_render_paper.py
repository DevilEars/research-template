#!/usr/bin/env python3
"""05_render_paper.py — thin wrapper around research.numbers.render_manuscript."""

from research.numbers import render_manuscript


def main() -> None:
    render_manuscript()
    print("paper: rendered paper/manuscript.md from template and numbers.json")


if __name__ == "__main__":
    main()
