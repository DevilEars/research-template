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

- Python version from `.python-version` (latest stable that numpy, pandas, scipy, statsmodels and lifelines support).
- Use uv with `uv.lock`. Ruff for check and format. pytest. pip-audit.
- `make check` (ruff check, ruff format --check, pytest, pip-audit --skip-editable) passes before a pull request.
- No secrets in the repo. Never commit data.

## Research rules

- Raw and processed data are never committed.
- Every number in `paper/manuscript.md` comes from `results/numbers.json` via the render script, never typed by hand, and only the template file is edited.
- Analyses change through `config.yaml`.
- New model code gets a known-answer test on simulated data.
- `make check` passes before a pull request.

## Locking a rule

Before any rule, threshold or decision criterion is written into `config.yaml` and
treated as locked:

1. State the quantity the rule measures and the nuisance factors that can change its
   value (cell composition, detection rate, sample size, cohort, platform).
2. Run it on simulated data that varies those factors over the ranges expected in the
   real data. Lock it only if it gives the intended answer across that range; otherwise
   revise or drop it. Commit the simulation as a test.
3. For any numerical threshold, also report the answer at reasonable neighbouring
   values. A result that flips between them is reported as threshold-dependent.
4. Choose the development dataset or split before any of its values are examined, or by
   a written rule. Design the rule on that data only.
5. Lock by committing the config with the date and one line stating what has and has
   not been seen.
6. Record every later change in `DEVIATIONS.md`: date, the change, the reason, what had
   been seen, and whether any reported result changes. The manuscript reproduces it.
7. Write predictions for later data (gene by gene or contrast by contrast) and commit
   them before that data is examined. Report wrong predictions as wrong.

## Repo-specific rules

None yet.
