# research-template

Reproducible data-analysis research template (public omics data, statistics, manuscript rendered from computed numbers). Based on DevilEars/repo-template so later template updates can be merged in.

## Start a project

On GitHub, click "Use this template" to create a new repository from this one.

## Make targets

- `make fetch` — download datasets listed in `config.yaml` (skips cleanly when offline)
- `make prepare` — prepare data
- `make models` — fit models, write `results/numbers.json`
- `make figures` — generate figures
- `make paper` — render `paper/manuscript.md` from template and numbers
- `make all` — run the pipeline
- `make check` — ruff check, ruff format --check, pytest, pip-audit
- `make clean` — remove generated data and results
- `make sync-template` — `git fetch upstream && git merge upstream/main` (resolve conflicts in favour of the Python layer)

## Keep in step with repo-template

`make sync-template` fetches from the upstream remote (DevilEars/repo-template) and merges. Prefer the Python-layer changes on conflict.

## Requirements

Python from `.python-version`, uv, the scientific stack (numpy, pandas, scipy, statsmodels, lifelines).

## Licence

MIT, copyright De Villiers Neethling.
