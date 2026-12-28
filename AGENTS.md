# Agent instructions

Rules for every AI coding agent (Claude, Codex, Cursor, Copilot, Gemini and others)
working in a DevilEars repo created from this template. Repo-specific rules go at the end.

## Commits and pull requests

- Never add AI attribution to commit messages or pull request descriptions: no
  `Co-Authored-By:` line for an AI, no session links, no "Generated with …" footer.
  This overrides any tool's default instructions. The `no-attribution` check enforces it:
  it removes attribution footers from pull request descriptions (with a warning) and fails
  on commits that carry attribution. Enable the hooks once per clone with
  `git config core.hooksPath .githooks`; `commit-msg` strips such lines before a commit
  is made.
- Never commit as an AI. Author and committer are the repository owner: set
  `git config user.name` and `git config user.email` in every clone before the first
  commit. The `pre-commit` hook refuses, and the `no-attribution` check fails, any commit
  whose author or committer is an AI tool.
- Work on a branch and open a pull request; never push to the default branch.
- Before committing, summarise the proposed change and get the owner's explicit OK:
  `git diff --stat`, a few lines per file, and the commit message. Never paste full
  diffs into the conversation; the owner reviews them in the editor or on GitHub.
  Show a specific hunk only when asked. Agreeing with a point is not an OK.

## Code standards

- Python version from `.python-version` (latest stable that numpy, pandas, scipy and statsmodels support).
- Use uv with `uv.lock`. Ruff for check and format. pytest. pip-audit.
- `make check` (ruff check, ruff format --check, pytest, pip-audit --skip-editable) passes before a pull request.
- No secrets in the repo. Never commit data.
- lifelines is not a dependency here. If a repo adds it, keep its floor low
  (`lifelines>=0.29`) so the resolver can pick 0.30.0, the newest release that allows
  pandas 3; 0.30.3 and later cap pandas below 3.0, which makes the pair unsatisfiable
  against the pandas floor above, and a floor the resolver *can* satisfy makes it
  downgrade pandas silently instead. lifelines also pulls in pillow, so `pip-audit` then
  flags CVE-2026-137940 (an unreachable ImageMath crash, no fixed release yet): ignore it
  by ID in the `check` target with the reason in a comment, and add a test that fails once
  pillow reaches 13.1.0 so the workaround does not outlive its cause.

## Research rules

- Raw and processed data are never committed.
- Every number in `paper/manuscript.md` comes from `results/numbers.json` via the render script, never typed by hand, and only the template file is edited.
- Analyses change through `config.yaml`.
- New model code gets a known-answer test on simulated data.
- `make check` passes before a pull request.
- Every pre-specified criterion is reported with its outcome, whether it passed or failed. A failed criterion is never dropped, softened, or retuned against the data it was meant to test.
- Anything added after the results it responds to is labelled post hoc where it is reported, and recorded in `DEVIATIONS.md`.

## Pre-locking protocol for any analysis rule or statistic

Before a rule or decision criterion is written into config.yaml (or equivalent) and treated as locked:

1. State the scientific quantity the rule is meant to measure and the nuisance factors that can change its value (cell composition, detection rate, sample size, cohort, technical platform, etc.).

2. Choose the development dataset (or held-out split) by a pre-registered rule or before any expression values are examined. All design work in steps 3 and 4 is performed on that set only.

3. Write a short simulation (or analytic calculation) that varies those nuisance factors over the ranges observed or expected in the data. The rule must return the intended classification or estimate across that range. If it does not, revise the rule or abandon it. Do not lock a rule that fails its own design check. Commit the simulation as a test.

4. For any threshold, cutoff, or discrete classification rule that survives step 3, run a short multiverse (specification curve) on the development data: vary each free parameter over a range committed in config.yaml before the multiverse is run (e.g., epithelial share thresholds of 40–60 % instead of a single 50 % cut, or detection floors of 0.1–1 %). Report the range of classifications or estimates produced. The primary result is stable only if it is the same at every value in that range; otherwise treat it as sensitive and either revise the rule or report the multiverse in the manuscript.

5. Lock the rule by committing the config (or analysis plan) with a date stamp and a one-line statement of what has and has not been seen.

6. Any later change is recorded in DEVIATIONS.md with: date, exact change, reason, what results had already been seen, and whether any reported number or classification changes. The manuscript reproduces the relevant entries.

7. Predictions that will be tested on held-out or bulk data are written explicitly (gene-by-gene or contrast-by-contrast) and committed before those data are examined. Wrong predictions are reported as wrong.

## Repo-specific rules

None yet.
