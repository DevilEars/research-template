<p align="center">
  <img src="docs/banner.jpg" alt="research-template banner" width="800">
</p>

<p align="center">
  <a href="https://github.com/DevilEars/research-template/actions/workflows/ci.yml"><img src="https://github.com/DevilEars/research-template/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/python-3.14-blue.svg" alt="Python 3.14">
  <img src="https://img.shields.io/badge/uv-locked-brightgreen.svg" alt="uv">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="MIT License"></a>
  <a href="https://github.com/DevilEars/research-template/stargazers"><img src="https://img.shields.io/github/stars/DevilEars/research-template?style=social" alt="Stars"></a>
</p>

# research-template

Every number in the manuscript is computed from `results/numbers.json`. Analyses change only through `config.yaml`. Based on [DevilEars/repo-template](https://github.com/DevilEars/repo-template) so template updates can be merged in.

## Quickstart

On GitHub, click **Use this template**. Then:

```bash
git config core.hooksPath .githooks
git config user.name "Your Name"
git config user.email "your-id+username@users.noreply.github.com"
uv sync
make all && make check
```

`make fetch` skips cleanly when offline. The example dataset in `config.yaml` is a placeholder.

## Pipeline

```mermaid
flowchart LR
  cfg[config.yaml] --> fetch
  fetch --> prepare
  prepare --> models
  models --> numbers[results/numbers.json]
  numbers --> paper[manuscript.md]
  template[manuscript.template.md] --> paper
```

Raw and processed data never enter git. The render script refuses unknown keys.

## What you get / what you do not get

| You get | You do not get |
|---------|----------------|
| Config-driven analyses (`config.yaml` only) | Hand-edited analysis scripts |
| Manifest with URL, date, SHA-256 | Raw or processed data in the repo |
| Known-answer tests on simulated data | Hand-typed numbers in the manuscript |
| Manuscript rendered from a template | One-off scripts that bypass config |
| `make check` (ruff, pytest, pip-audit) | AI attribution or AI commit identities |

## Make targets

| Target | Action |
|--------|--------|
| `fetch` | Download datasets listed in `config.yaml` |
| `prepare` | Prepare data |
| `models` | Fit models; write `results/numbers.json` |
| `figures` | Generate figures |
| `paper` | Render `paper/manuscript.md` from template and numbers |
| `all` | Run the full pipeline |
| `check` | ruff check, ruff format --check, pytest, pip-audit |
| `clean` | Remove generated data and results |
| `sync-template` | `git fetch upstream && git merge upstream/main` (prefer Python-layer changes on conflict) |

## Keep in step with repo-template

Add the upstream remote once:

```bash
git remote add upstream https://github.com/DevilEars/repo-template.git
```

Then `make sync-template`. Resolve conflicts in favour of the Python layer.

## Requirements

Python from `.python-version`, uv, numpy, pandas, scipy, statsmodels, lifelines.

## Licence

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Released under the [MIT Licence](LICENSE).  
Copyright © 2026 De Villiers Neethling.

You are free to use, modify, and distribute this template. The only requirement is that the copyright notice and licence text remain intact.
