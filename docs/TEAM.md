# How We Work Together

A simple workflow for two students on two laptops, each with an AI agent. Goals: never
overwrite each other's work, both understand everything (we both present), and contribute
roughly equally.

## 1. Onboarding (partner, first time; ~10 minutes)

1. Accept the GitHub invite to the private repo https://github.com/shourya-g/156_final_project (check email or github.com/notifications).
2. Clone and set up Python:
   ```bash
   git clone https://github.com/shourya-g/156_final_project.git
   cd 156_final_project
   # with uv (recommended: `brew install uv` if missing)
   uv venv --python 3.12 .venv
   uv pip install --python .venv/bin/python -r requirements.txt
   # or without uv (needs python3.12):
   #   python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
   .venv/bin/python code/00_check_setup.py   # all rows should say OK
   ```
3. Open the folder in VS Code (`code .`). The Python interpreter `.venv/bin/python` is
   pre-selected.
4. Start Claude Code in the project folder (`claude`) or Codex. Both read `CLAUDE.md` /
   `AGENTS.md` automatically, which point to the context files.
5. Read, in this order: [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) → [NOTES.md](NOTES.md) →
   this file → [PLAN.md](PLAN.md). Skim the paper's Tables 2, 4, 6, 7.
6. Put your name in PROJECT_CONTEXT.md (top) and claim tasks in PLAN.md (via a small PR —
   good practice for the workflow below).

## 2. Git workflow (keep it simple)

**Rule: `main` always works.** Nobody commits directly to `main`; everything goes through a
short-lived branch + pull request (PR).

```bash
git checkout main && git pull                 # 1. start from the latest main
git checkout -b replicate-table4              # 2. one branch per task
# ... work, run your script from a clean session ...
git add code/03_replicate_table4.py output/tables/table4.csv
git commit -m "Replicate Table 4 cols 1-5 (OLS)"   # 3. small commits, clear messages
git push -u origin replicate-table4           # 4. push
gh pr create --fill                           # 5. open a PR (or use the GitHub website)
```

6. **The other person reviews the PR** (optionally with Codex as a second reviewer): runs
   the script, checks numbers against the paper, asks questions. The author explains the
   change (call or message) *before* merging — this is how we both learn everything.
7. Merge on GitHub ("Squash and merge"), delete the branch, then everyone `git pull` on main.

Branch names: `<area>-<task>`, e.g. `clean-samples`, `replicate-table4`, `replicate-iv`,
`reanalysis-neyman`, `reanalysis-iv`, `docs-plan`.

If `git pull` reports a conflict: stop, don't force anything, and message the other person.
Conflicts should be rare if we follow file ownership below.

## 3. File ownership (so we never edit the same file at once)

One owner per script; the other person changes it only via a PR reviewed by the owner.

| File | Purpose | Owner |
|---|---|---|
| `code/00_check_setup.py` | environment check | shared (done) |
| `code/utils.py` | shared helpers (paths, `regress`, `joint_F`, figure style, RepCheck) | ___ |
| `code/01_clean.py` | build samples + analysis variables → `data/clean/` | ___ |
| `code/02_summary_stats.py` | Tables 1A, 1B, 2 | ___ |
| `code/03_replicate_table4.py` | Table 4 (+ Figures 3, 4) | ___ |
| `code/04_replicate_iv.py` | Tables 6, 7 (+ Figure 5) | ___ |
| `code/05_robustness.py` | zone FE, zone clustering, no covariates, .do spec, drop a district | ___ |
| `code/06_assumption_checks.py` | Table 3 balance, Table 1C attrition, voucher lottery (Fig 2), missingness | ___ |
| `code/07_reanalysis_experiment.py` | Neyman, FRT, stratified, Lin (Z → D) | ___ |
| `code/08_reanalysis_iv.py` | Wald/LATE, compliers, FAR, IV inequalities, incentive vs distance | ___ |
| `code/09_sensitivity.py` | exclusion-restriction sensitivity, attrition bounds | ___ |
| `code/99_collect_replication_check.py` | merges per-script checks into one table | shared |

To avoid merge conflicts in shared outputs, **each script writes its own files**
(e.g. `output/tables/repcheck_03.csv`; `./run_all.sh` runs everything in order), and `99_collect_…` combines them into
`output/tables/replication_check.csv`.

Docs: `PLAN.md` — both edit, but only your own rows. `PROJECT_CONTEXT.md`, `CLAUDE.md`,
`AGENTS.md` — change only via a PR that the other person approves.

## 4. Keeping both AI agents consistent

- Both agents read the same `CLAUDE.md` (Claude Code) / `AGENTS.md` (Codex, identical copy)
  → `docs/PROJECT_CONTEXT.md`. These are the single source of truth.
- When a decision changes (e.g. which spec to replicate): add a line to the **decisions log**
  (PROJECT_CONTEXT §11), update the affected doc, and merge it via PR so the other person's
  agent sees it after `git pull`.
- After editing `CLAUDE.md`, run `cp CLAUDE.md AGENTS.md`.
- Start each agent session with: "Read CLAUDE.md and docs/PLAN.md; I'm working on task X on
  branch Y." Don't let the agent edit files owned by the other person.
- Codex as reviewer: ask it to check a PR's code and compare numbers with the paper; it
  should not push changes itself.

## 5. Task board

[PLAN.md](PLAN.md) is the checklist. Each row has an owner and a status
(`todo` / `doing` / `review` / `done`). Update your row when you start, open a PR, or merge.

## 6. Sync

- **Short check-in every 1–2 days** (10–15 min call or chat). Each person shares:
  1. what changed (merged PRs),
  2. key numbers (ours vs. paper),
  3. problems / decisions needed,
  4. next task.
- Put decisions in the decisions log right after the check-in.

## 7. Both of us learn everything

- Before merging, the author explains the PR to the reviewer in plain words (what, why, how
  to read the output). If the reviewer can't re-explain it, it's not ready.
- Every script starts with a header: what it does, why, inputs/outputs, textbook chapter/page.
  These headers double as video notes.
- Before recording, each person gives a dry run of the *other* person's main section.

## 8. Tracking contributions (for the report's Contribution section)

- Git history records who wrote what (`git log --author`). Keep commits under your own name.
- PLAN.md owners show who led each task; PR reviews show who reviewed.
- At the end, write the Contribution paragraph from PLAN.md + PR list, e.g.
  "A led data cleaning and the experiment re-analysis; B led the IV replication and
  re-analysis; both reviewed all code, wrote the report, and presented."
