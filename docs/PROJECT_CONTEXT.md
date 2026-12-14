# Project Context — STAT 156 Final Project (Thornton 2008)

Shared context for both team members **and** both AI agents (Claude Code, Codex).
Sections 1–8 are fixed facts and decisions. Section 9 is a loose starting direction
(the current, refined plan lives in [PLAN.md](PLAN.md)). Section 10 lists working
principles. Section 11 is the decisions log: **update it whenever a decision changes**.

Team: **[Name A]** (repo owner) and **[Name B]** (partner). Fill in names here once.

---

## 1. About us and how to help

- We are a group of 2 students in STAT 156 (Causal Inference, UC Berkeley, Prof. Peng Ding,
  Fall 2026). We work on our own laptops (one MacBook + VS Code; partner's setup may differ),
  each possibly using AI agents (Claude Code / Codex).
- We have finished the course's oral exam, so we know the main concepts (potential outcomes,
  randomization tests, Neyman, stratification, Lin's adjustment, propensity scores/IPW/DR,
  IV/LATE, compliance types, TSLS, mediation), but we are not experts. **Explain things clearly
  and simply when it matters**, especially anything we will have to explain in the video.
- The video must be in our own words, so we both need to **understand every step**. Prefer
  clear, simple code and explain choices.
- Work in small steps and check in before big decisions.

## 2. Folder contents (original download)

- `data/raw/113268-V1/` — official AEA replication package (openICPSR project 113268,
  doi:10.3886/E113268V1):
  - `Thornton-HIV-Testing-Data.dta` — main data (~800 KB, 4,820 rows × 44 columns)
  - `Thornton-HIV-Testing-AER.do` — author's Stata code for the tables. Reference for
    variables, samples and specifications. **But see section 6 verification notes: it does
    not match every published table exactly.**
  - `Theoretical-Dist.-of-Incentives.dta`, `Figure-4-A.do`, `Figure-4-B.do` — figure code/data
  - `Readme.pdf` (variable list), `LICENSE.txt` (code: BSD-3; data: CC BY 4.0)
- `docs/references/thornton_2008_aer.pdf` — the paper. NIH/PMC author manuscript of the AER
  article; content matches but page layout differs. **Cite the published AER version.**
- `docs/references/ding_causal_inference.pdf` — course textbook: Peng Ding, *A First Course in
  Causal Inference* (arXiv 2305.18793), ~490 pages. **PDF page = printed page + 26.**
- `docs/references/STAT156_Project_Brief.pdf` — assignment, rubric, syllabus, paper choice
  and initial plan (original rubric and syllabus attached at the end).
- Optional secondary source (not downloaded): Harvard Dataverse doi:10.7910/DVN/ZX3VEV.
  Unverified; possibly another copy of the data. Only investigate if the AEA package turns
  out to be missing something. File list via:
  `https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi:10.7910/DVN/ZX3VEV`

## 3. The assignment (fixed requirements, from the TA and syllabus)

- Choose a published paper with public data.
  1. **Replication:** use the same dataset as the paper to replicate its main results.
  2. **Re-analysis:** apply different methods **from this class** to the same dataset and
     compare the findings. A new dataset is not needed.
- Must be a real-world application with coding, not just theory or methodology.
- If our data or results differ from the paper's, explain the differences and their implications.
- No fixed number of methods, questions or derivations; graded on completeness, quality and
  depth per the rubric. Use judgment on scope.
- Deliverables: a **final report of 15–20 pages (LaTeX)** and a **20–30 minute video**; both
  members must present.
- Data must be publicly available. Software: R or Python.

## 4. Grading rubric (40 points) — the target for everything

**Report (20):**

| Section | Pts | What it must cover |
|---|---|---|
| Contribution | 0 | Who did what (if omitted, assumed 50/50). Both members normally get the same score. |
| Introduction | 2 | The paper's question and answer; our own re-analysis question (if different) and its result. |
| Data | 2 | Describe and clean the data; replicate and interpret summary statistics of key variables. |
| Replication | 6 | Identification method and why; assumptions in English AND math; replicate main results + a robustness check (our own if the paper has none); appraise assumptions (e.g. balance, confounding); figures and tables that support the text. |
| Re-analysis | 5 | Re-analyze with methods from this class; why they apply; compare findings and explain differences; good figures and tables. |
| Conclusion | 0 | Recommended: summarize; clarify the replication and re-analysis. |
| Appendix | 2 | Code. |
| Overall | 3 | Clean, logical writing; appropriate length; proper citations. |

Suggestions: short intro and conclusion; typeset text and math like a paper; start each
section or paragraph with a one-sentence summary.

**Video (20):** appropriate length (20–30 min) and both members present (10); slides clean,
focused, logical (5); delivery clear, in our own words, not reading from the paper or relying
fully on AI (5).

## 5. Decisions already made

- **Paper: Thornton (2008).** Why we chose it over alternatives (climate papers using synthetic
  control/DiD with one treated country; Card & Krueger; LaLonde/RHC; Job Corps):
  - A randomized experiment with noncompliance, so it supports MANY course methods
    (experiments + IV). Single-treated-unit designs (synthetic control) are outside the course
    core and leave little room for re-analysis.
  - Public data AND the author's code.
  - Real assumptions to appraise (exclusion, attrition, small subsamples).
  - NOT used anywhere in the course textbook (checked; Job Corps, JOBS II, LaLonde,
    Karolinska, the flu shot data and Angrist et al. 2009 all appear in the book).
  - Backup paper if something breaks: Oregon Health Insurance Experiment (Taubman et al. 2014,
    *Science*; data via NBER).
- **Language:** Python (course allows R or Python).
- **Tools:** Claude Code is the main builder; Codex reviews code and numbers via `AGENTS.md`;
  only one agent edits a given file at a time; git branches for parallel work and reviews.
- **Report:** LaTeX on Overleaf (shared). **Slides:** to be decided.
- **Deadline: Tuesday 2026-12-15** (report + video). Day-by-day schedule in PLAN.md.

## 6. The paper (facts)

Thornton, R. L. (2008). "The Demand for, and Impact of, Learning HIV Status." *American
Economic Review* 98(5): 1829–1863. doi:10.1257/aer.98.5.1829

- **Setting:** rural Malawi, 2004, Malawi Diffusion and Ideational Change Project (MDICP)
  sample in Rumphi, Mchinji and Balaka districts; ~120 villages (119 in regressions).
- **Design:** free door-to-door HIV testing. Respondents randomly drew vouchers of $0–$3
  (mean ≈ $1.01; 22% drew zero), redeemable only on collecting results at a results (VCT)
  center. Results centers were placed at random locations within zones, so distance is random
  (mean ≈ 2 km; >95% within 5 km).
- **Samples:** main analysis sample 2,812; follow-up sample 1,524 (Balaka and Rumphi), about
  2 months later. At follow-up, respondents received ~30 cents and could buy subsidized
  condoms only with that money (separate from the incentive, which limits the "incentive money
  buys condoms" concern).
- **Specification:** controls are age, age², male, HIV status, simulated average distance to
  zone, district dummies. SEs clustered by village. Instruments: any incentive, amount,
  amount², distance, distance² (and interactions with gender and HIV). IV estimates are
  interpreted as LATEs.
- **Key results** (all verified against the paper's tables in session 1):
  - Table 4 (attending the results center, OLS): any incentive +0.431 (col 1); each extra
    dollar +0.091 (col 2); over 1.5 km −0.037 (col 5, *not* significant; text says 3.8
    points); HIV-positive −0.055 (col 1). Without an incentive, 34% learned their results.
  - Table 6 (first stage, sexually active, n = 1,008): F = 74.98 (got results) and 193.29
    (got × HIV).
  - Table 7 (IV, sexually active, n = 1,008): coefficient on Got × HIV for number of condoms
    = +1.689 (5% level), but this is the HIV+ minus HIV− *difference*; the HIV+ effect itself is
    Got + Got×HIV = 1.39 (p = 0.07). For any purchase = +0.248 (n.s.). Coefficient on Got (= effect for
    HIV-negatives) ≈ 0 (−0.069 and −0.303).
  - Other tables: 1 attrition/acceptance; 2 summary stats; 3 balance; 5 heterogeneity;
    8 probit/biprobit; 9–11 beliefs; 12 costs. Figures: 1 map; 2 voucher distribution;
    3 attendance by incentive; 4 distance curves; 5 condom purchases.
- **Robustness in the paper:** excluding centers > 9 km; excluding nurses who deviated from
  the randomization; probit/biprobit; center fixed effects.
- **Known issues:** ~25% attrition at follow-up (higher for HIV-positive; the paper says
  incentives and distance did not predict attrition); small HIV-positive sample (52 in the
  IV sample); purchases ≠ use; possible direct effect of the cash incentive (exclusion).

### 6a. Verification notes (added in session 1 — read these)

1. **Sample sizes reproduce exactly** with the .do file's `MainSample` rule: 2,812 main;
   119 villages; 16 zones; 1,524 follow-up; 1,008 sexually active in the follow-up (57
   villages); 52 HIV+ among them.
2. **The posted .do file (dated March 13, 2008) does NOT match several published tables.**
   - Table 4: paper has 5 OLS columns including amount² (col 3); .do has 4 OLS columns and
     never creates amount².
   - Table 3 and Table 1C: paper regresses on any, amount, amount², distance, distance²;
     .do uses `any tinc under`.
   - Tables 6–7: paper's instruments are any, amount, amount², distance, distance² (20
     instruments after interactions with male and HIV); .do uses `any tinc under` (12).
   So: **the published tables are the target; the .do is a guide for variable names and
   samples.** We will try both and document differences (decision pending; see section 11).
3. **"Got × HIV" is a difference, not the HIV+ effect.** In Table 7 the HIV+ effect is
   Got + Got×HIV: e.g. −0.303 + 1.689 ≈ 1.39 condoms (p = 0.07, as the table's p-row
   reports); any purchase: −0.069 + 0.248 ≈ 0.18 (p = 0.30).
4. **"Excluding centers > 9 km" is not something we can redo.** Those centers were re-sited
   before the data were collected; max distance in the data is 5.2 km. **Nurse IDs are not
   in the data**, so the "drop deviating nurses" check can't be redone either. Center (zone)
   fixed effects and zone-level clustering *can* be done.
5. **Variable-name traps:** `anycond` = bought condoms from the interviewer (main outcome);
   `bought` = *self-reported* buying condoms elsewhere (Table 7 cols 5–6). Stata
   abbreviations in the .do: `simave` = `simaverage`, `followup_test` = `followup_tested`,
   `followupsu`/`followups` = `followupsurvey`.
6. **Incentive probability differs by district** (any incentive: Mchinji 83%, Balaka 88%,
   Rumphi 64%; Rumphi got one voucher instead of two). District is effectively a
   randomization stratum, and pooled comparisons must account for it.

## 7. Course concepts that apply (textbook chapter + PDF page)

Cite chapter + page when used; search the book for the relevant chapter and follow its
notation. Don't read the whole book. (PDF page = printed page + 26.)

- Ch 2: potential outcomes, SUTVA (p. 41–46).
- Ch 3–4: completely randomized experiment; Fisher randomization test (exact under the sharp
  null; p. 51–54); Neyman difference-in-means and conservative variance (Theorem 4.1, p. 70).
- Ch 5: stratified randomized experiments; stratified estimator and variance (p. 85–98).
- Ch 6: regression adjustment; Lin's estimator (fully interacted OLS, centered covariates,
  robust SEs; p. 111–117).
- Ch 21: IV / encouragement design (p. 307–323): compliance types; assumptions:
  randomization (21.1), monotonicity (21.2), exclusion (21.3); LATE = (effect of Z on Y) /
  (effect of Z on D) (Theorem 21.1, p. 310); covariates (Section 21.3, p. 313); weak IV
  (Section 21.4, p. 314–316, incl. the Fieller–Anderson–Rubin interval, 21.4.2); multi-valued
  treatment received (Theorem 21.3, p. 323).
- Ch 22: disentangling mixtures of compliance types (Theorem 22.1, p. 328); IV inequalities
  as testable implications (Theorem 22.2, p. 330).
- Ch 23: TSLS (Definition 23.3, p. 347); just- vs over-identified (Sections 23.4–23.5);
  single IV: TSLS = ratio (Theorem 23.1, p. 350); control function (p. 353).
- Possibly: Ch 17–18 sensitivity analysis (for exclusion violations); Ch 26 principal
  stratification (p. 375+; attrition as "truncation by death", Section 26.4.1).

## 8. Team collaboration

- We work in parallel on separate laptops, so we need a workflow where we don't overwrite
  each other, both understand everything (we both present), and contribute roughly equally
  (the report has a Contribution section).
- Shared tools: a private GitHub repo for code and outputs; Overleaf for the LaTeX report;
  a shared place for slides (TBD).
- Rough split to start (can change): one leads data cleaning + replication, the other leads
  re-analysis; we review each other's work, both write the report, both present.
- Both agents follow the same `CLAUDE.md` / `AGENTS.md` / `docs/PROJECT_CONTEXT.md`; keep
  these in the repo and up to date. Details: [TEAM.md](TEAM.md).

## 9. Initial direction (LOOSE — refined version in PLAN.md)

- Replication: the main tables (summary stats, balance, incentive effects on learning results,
  first stage, IV effects on condoms) + a robustness check.
- Re-analysis: design-based analysis of the randomized incentive (Neyman, FRT, stratification,
  Lin) and the IV/LATE framework (compliance types, Wald vs TSLS, incentive vs distance as
  separate instruments, IV inequalities), plus assumption appraisal (balance, first-stage
  strength, attrition, sensitivity to exclusion violations).

## 10. Working principles

- `data/raw/` is never modified (files are read-only). The .do file is the reference for
  variables and samples; the published tables are the target numbers.
- Scripts run top-to-bottom from a clean session (they become the code appendix).
- Match Stata where possible (e.g. pyfixest with village-clustered SEs, CRV1).
- Track replicated vs paper numbers honestly (a `replication_check` table); **never tweak
  code to force a match**.
- When using a course method, note the textbook chapter/page and why it applies.
- Clear, simple code two students can explain in a video; each script starts with a short
  "what this does and why" header.
- Small steps; check in before big decisions; keep `CLAUDE.md` and this file updated, with
  entries in the decisions log below.

## 11. Decisions log

Newest at the bottom. Format: date — decision — why — who.

- 2026-12-07 — Paper: Thornton (2008); language Python; report LaTeX on Overleaf — see §5 — both.
- 2026-12-07 — Folder layout `data/raw`, `data/clean`, `code`, `output/{tables,figures}`,
  `docs`, `report`, `slides` — clean separation, raw data read-only — setup session.
- 2026-12-07 — Python 3.12 venv with pinned `requirements.txt` — both laptops get identical
  numbers — setup session.
- 2026-12-07 — Data may be committed to the private repo (data are CC BY 4.0; code BSD-3).
  Keep the repo private because `docs/references/` holds copyrighted PDFs — setup session.
- 2026-12-08 — Private repo created: https://github.com/shourya-g/156_final_project; partner (GitHub: philipc22) invited with write access — setup session.
- 2026-12-09 — Replicate the **published** specification; the .do-file spec is robustness
  variant E. (Chosen by Claude as proposed; confirm.) Result: 481/489 numbers match exactly.
- 2026-12-09 — All regressions via `utils.regress()` (linearmodels; pyfixest can't do two
  endogenous regressors). Figure 4 drawn as binned means instead of the Fan regression.
- 2026-12-09 — Steps 1–4 done and pushed straight to main (no PR, by choice); summary in
  docs/RESULTS_STEPS1-4.md. Key new findings: voucher lottery deviated from plan; vouchers
  predict follow-up (differential attrition).
- 2026-12-09 — Deadline recorded as Sunday 2026-12-13 (misread); corrected 2026-12-13 to
  **Tuesday 2026-12-15**. Scope trimmed to must-haves (PLAN.md).
- 2026-12-13 — Repo to be made public (so a partner's agent can read it). Textbook + paper
  PDFs removed from the repo and its history; git-ignored, download links in README.
- 2026-12-14 — Checked against the paper: (a) condoms at follow-up could only be bought with
  the ~30¢ given at the interview (supports exclusion); (b) Table 3 prints 2.034*** for age
  with SE 0.993 (p ≈ 0.04, so ** at most); (c) the paper discusses the lottery deviation in
  the main text (possible redraws; robust to dropping deviating nurses), so we say it
  "underplays", not "does not discuss". Nurse IDs and household IDs are not in the public data.
- 2026-12-14 — Slides: PowerPoint, built by an AI agent from `slides/POWERPOINT_PROMPT.md`;
  `slides/build_slides.py` is the single source of slide text (wireframe PDF + prompt).
  Split: Philip 13 min, Shourya 11.5 min, both 2 min (26.5 min). No word-for-word script.
- 2026-12-14 — Code appendix prints every script (appendix doesn't count toward the page limit).
- PENDING — Exact due time on Tuesday 12-15.
