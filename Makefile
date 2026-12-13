.PHONY: fetch prepare models figures paper all check clean sync-template

# Thin wrappers. Analyses change through config.yaml.

fetch:
	uv run python scripts/01_fetch.py

prepare:
	uv run python scripts/02_prepare.py

models:
	uv run python scripts/03_models.py

figures:
	uv run python scripts/04_figures.py

paper:
	uv run python scripts/05_render_paper.py

all: fetch prepare models figures paper

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run pytest
	uv run pip-audit --skip-editable

clean:
	rm -rf data/raw/* data/processed/* results/* paper/manuscript.md
	find . -type d -name __pycache__ -exec rm -rf {} +

# Keep in step with repo-template. Resolve conflicts in favour of the Python layer.
sync-template:
	git fetch upstream
	git merge upstream/main
