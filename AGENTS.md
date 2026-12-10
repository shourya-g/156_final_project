# CLAUDE.md — STAT 156 Final Project (Thornton 2008, HIV testing in Malawi)

> `AGENTS.md` is an identical copy for Codex. After editing this file run `cp CLAUDE.md AGENTS.md`.

**Read first:** [docs/PROJECT_CONTEXT.md](docs/PROJECT_CONTEXT.md) (full context, facts,
decisions log). Then [docs/PLAN.md](docs/PLAN.md) (task board), [docs/NOTES.md](docs/NOTES.md)
(paper/data/.do notes), [docs/TEAM.md](docs/TEAM.md) (git workflow, file ownership).

## Goal
Two-person STAT 156 (UC Berkeley, Prof. Peng Ding) final project:
1. **Replicate** the main results of Thornton (2008, *AER* 98(5):1829–63) from the AEA package.
2. **Re-analyze** the same data with **methods from this course** (Ding, *A First Course in
   Causal Inference*) and compare.
Deliverables: 15–20 page LaTeX report (Overleaf) + 20–30 min video, both present.

## Rubric essentials (report 20 pts)
Intro 2 · Data 2 (clean + summary stats) · **Replication 6** (identification, assumptions in
English AND math, main results + robustness check, appraise assumptions, good tables/figures) ·
**Re-analysis 5** (course methods, why they apply, compare + explain differences) ·
Appendix 2 (code) · Overall 3 (writing, length, citations). Video 20: length + both present 10,
slides 5, delivery in own words 5.

## Folder layout
```
data/raw/113268-V1/   AEA package — READ-ONLY, never modify
data/clean/           analysis datasets written by code/01_*.py
code/                 numbered scripts (01_, 02_, …) + shared helpers in code/utils.py
output/tables/        CSV/LaTeX tables (incl. replication_check.csv)
output/figures/       PDF/PNG figures
docs/                 context + notes + plan; docs/references/ = paper, textbook, brief PDFs
report/  slides/      exported LaTeX / slide files (report is written on Overleaf)
```

## Working principles
- **Users are students who must explain everything in a video.** Explain choices simply;
  prefer clear, short code over clever code. Small steps; check in before big decisions.
- Raw data is never modified. Published tables are the target numbers; the .do file is the
  guide for variable names/samples (it does **not** match some published tables — see
  PROJECT_CONTEXT §6a).
- Scripts run top-to-bottom from a clean session: `.venv/bin/python code/NN_name.py`;
  `./run_all.sh` runs everything in order (01 must run before the others).
  Each starts with a header docstring: what it does, why, inputs, outputs, textbook refs.
- Match Stata: use `utils.regress()` for every OLS/2SLS (linearmodels IV2SLS, clustered by
  village, `debiased=True` = Stata's small-sample correction). pyfixest can't do two
  endogenous variables (Table 7), so it is only a cross-check.
- Record paper vs. our number for every replicated estimate in `output/tables/replication_check.csv`.
  **Never tweak code to force a match**; document differences instead.
- When using a course method, cite chapter + PDF page of `docs/references/ding_causal_inference.pdf`
  (PDF page = printed page + 26) and say why it applies.
- Only one agent edits a given file at a time. Work on a branch, not `main` (see TEAM.md).
- Record decisions in the decisions log (PROJECT_CONTEXT §11) and tasks in PLAN.md.
- Don't put personal info (names, emails) in code or outputs.
