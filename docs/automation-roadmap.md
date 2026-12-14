# Automation roadmap

What the first study built on this pattern
([cnr1-crc-composition](https://github.com/DevilEars/cnr1-crc-composition), preprint
[aiXiv 261213.000016](https://www.aixiv.science/abs/aixiv.261213.000016)) taught us, and the
order in which to fold it back into the template and automate the research flow.

Reviewed with the `best-tech-lead` skill on 13 December 2026; its changes are included.

## Goal

The next study starts from a template that already does what the first one learned the hard
way, and stays honest without the owner having to watch every step.

```mermaid
flowchart LR
  RT[repo-template<br/>agent rules, guards] -->|sync-template| RS[research-template<br/>pipeline, render, PDF, pre-registration lock]
  RS -->|Use this template| S1[study repo<br/>cnr1-crc-composition]
  RS -->|Use this template| S2[study repo<br/>next study]
  S1 -. proven patterns, ported by hand .-> RS
  S2 --> CI{CI}
  CI -->|every PR| C1[make check and rendered files up to date]
  CI -->|weekly| C2[full rerun; issue on drift]
  CI -->|tag| C3[PDF on release; Zenodo]
  CI -->|label or manual| C4[referee review by a different model]
  SK[devilears-skills<br/>research-cycle, methods-referee] -.guides.-> S2
```

## Tech lead review (13 December 2026)

Verdict: approve with changes. The first draft of this roadmap had three items that were
over-engineered or fragile; the phases below already include the fixes.

| Severity | Item | Issue | Fix |
|---|---|---|---|
| High | Pre-registration check | Checking that criteria were committed before results relies on commit order, which squash merges collapse | Criteria lock: criteria and a lock file (hash, date) land in their own PR; CI fails a later PR that changes the lock; the models step records the lock hash in `numbers.json` |
| Med | Robustness scaffolding in the template | Generalising from one study guesses the API before a second study shows the real shape | Rule of two: keep it in `cnr1-crc-composition` until the next study needs it |
| Med | Automated referee on every PR | Costs per run, non-deterministic, needs a secret on every PR | Run on request (PR label or manual trigger), only for `paper/` changes |
| Low | Weekly full rerun | Upstream data drifts; raw diffs every week would bury the owner in issues | Open an issue only when a published number moves beyond a tolerance; cite changed manifest checksums |
| Low | Moving `cnr1-crc-composition` onto the template | Unrelated git histories make merges painful | Port by hand from study to template; move the study to the template's Python version on its own branch |

What to check next if this does not hold: whether the criteria lock survives the real merge
flow. Test it once with a throwaway PR before relying on it.

## Principles

- **Rule of two.** Move code into the template only once two studies need it. Until then it
  stays in the study that proved it.
- **Port, don't merge.** Study repos not created from this template have unrelated histories;
  copy proven changes across by hand on a branch.
- **Honesty by construction.** Pre-specified criteria are locked before results exist, and
  post hoc work is labelled automatically.
- **The owner decides at gates.** Automation prepares; every commit still lands through a
  summary (`git diff --stat`, a few lines per file, the message) and the owner's explicit OK.

## Phase 1: port what is proven and generic

From `cnr1-crc-composition`:

| Item | What it does |
|---|---|
| `README.template.md` rendering | `scripts/05_render_paper.py` renders README and manuscript from `results/numbers.json`, so README numbers cannot drift |
| `make pdf` | pandoc (pypandoc-binary) to Typst (typst package) in a `paper` dependency group; no LaTeX; no build date, so identical input gives identical bytes; PDF committed |
| True minus signs | `numbers.render` writes negative numbers with U+2212, with a test |
| `CITATION.cff` skeleton | Fill-in fields for title, author and ORCID, version and licence; validated against CFF 1.2.0 |
| `AGENTS.md` rules | Fetch and read `main` before proposing changes; stop if the branch is behind `main` |
| CI: rendered files up to date | Fails a PR whose `paper/manuscript.md`, `README.md` or PDF do not match their templates and `numbers.json` |

## Phase 2: lock pre-registration; write the playbook

- **Criteria lock.** Criteria land on `main` in their own PR, together with a lock file
  holding their hash and date. CI fails any later PR that changes the lock, and the models step
  writes the lock's hash into `numbers.json`. This survives squash merges, which a check on
  commit order would not. Post hoc analyses carry `post_hoc: true` in `config.yaml`, and the
  manuscript template prints the label from it.
- **`research-cycle` skill** in `devilears-skills`: question, literature check, exploratory
  analysis, criteria locked, pipeline, robustness, referee, draft, referee again, submit.
  Each gate ends with a summary and the owner's OK.
- Test the lock once with a throwaway PR through the real merge flow before relying on it.

## Phase 3: the second study, and a scout

- **Screen mode** in `cnr1-crc-composition`: the composition-adjusted model for every gene in
  the cannabinoid set (*CNR1*, *CNR2*, *GPR55*, *TRPV1*, *FAAH*, *MGLL* and others) across all
  cohorts, with multiple-testing correction; TCGA pan-cancer cohorts as config entries.
- **Weekly scout** (a scheduled task, like the thiel-ideas screening): new public datasets
  and papers on cannabinoid-system genes in cancer, appended to a backlog file for the owner to
  choose from.
- When screen mode needs the robustness tools (leave-one-out variants, matched random gene
  sets, positive controls, normal-calibrated prediction), that second use moves them into this
  template.

## Phase 4: hands-off checks

- **Referee on request.** A workflow run by a PR label or by hand, for `paper/` changes only,
  runs the `methods-referee` skill with a different model from the one that did the analysis
  and saves the review as a workflow artifact. Its API key is a repository secret the owner
  adds; it never appears in chat or code.
- **Weekly drift check.** Rerun the full pipeline from fresh downloads; open an issue only when
  a published number moves beyond a set tolerance, citing the manifest checksums that changed.
- **Release workflow.** On a tag, build the PDF and attach it to the GitHub release; Zenodo, if
  connected, archives it with a DOI.
- **Submission to aiXiv through its agent API**, with three safeguards:
  1. *The owner presses the button.* `make submit` defaults to a dry run that prints exactly
     what would be sent; a real submission or new version runs only from a GitHub workflow
     the owner starts by hand. Submitting publishes publicly and permanently under the
     owner's name, so no agent or schedule submits on its own.
  2. *The token stays out of chat and code.* An agent token with the `submit` scope only,
     stored as the repository secret `AIXIV_TOKEN`; the `review`, `reply` and `discuss`
     scopes stay off until there is a reason for them.
  3. *Metadata comes from the repository.* Title, abstract, keywords, licence and authors are
     read from the rendered manuscript and `CITATION.cff`, never typed into a request. The
     returned `aixiv_id` is written back into `CITATION.cff` and the README, and revisions use
     the versions endpoint.

  Before building it: check the endpoints and fields against aiXiv's own documentation (the
  one-pager we have is a second-hand summary, and its `skill.md` could not be loaded), and
  find the allowed values of `authorship_type`. The owner is the author and AI systems are
  credited by role, so papers use a human or hybrid authorship value if aiXiv offers one;
  if it offers only `ai`, the owner decides per paper. Skip the MCP route, which would let
  agents submit without this gate. First use: version 1.1 of the CNR1 paper, correcting the
  author display and linking the preprint from the repository.

## Housekeeping

- Turn on automatic deletion of head branches in every repo.
- Agents push branches only; the owner opens pull requests.
- Move `cnr1-crc-composition` from Python 3.12 to this template's version on its own branch.
- Spec the self-hosted git connector, which removes AI attribution footers at the source.
