# Plan / Task Board

Status: `todo` · `doing` · `review` (PR open) · `done`. Owners: fill in (A = ___, B = ___).
Update only your own rows; add rows as needed. **Deadline: Tuesday 2026-12-15.**

## Schedule (3 days left as of Sun 12-13)
| Day | Code | Writing / video |
|---|---|---|
| Sun 12-13 | Step 5: experiment re-analysis (4.1–4.3); start Step 6 (4.5–4.6) | Both read RESULTS_STEPS1-4.md; Philip sets up; draft assumptions (2.10); Overleaf skeleton |
| Mon 12-14 | Finish Step 6 (4.7–4.8) + sensitivity (5.2, 5.3); final figures + LaTeX tables | Write Data, Replication, Re-analysis; slide outline + slides; record video in the evening if possible |
| Tue 12-15 | Code appendix; final `./run_all.sh` check | Intro, Conclusion, Contribution; full read-through; record/finish video; **submit** |

**Must-have** for the rubric: 4.1, 4.2, 4.3, 4.5, 4.6, 4.7, 4.8, 5.2, 5.3 + report + video.
**Nice-to-have** (only if ahead): 4.4 dose-response, 4.9 voucher vs distance, 4.10 IV inequalities.

**Re-analysis question (proposed):** *How much of Thornton's two conclusions survive simple,
design-based methods from STAT 156?* (1) The incentive effect on learning status, analyzed
as a stratified randomized experiment; (2) the effect of learning HIV-positive status on
condom purchases, analyzed with a just-identified Wald/LATE estimator, weak-IV-robust
inference, IV inequalities, and sensitivity to violations of the exclusion restriction.

Summary of Steps 1–4: [RESULTS_STEPS1-4.md](RESULTS_STEPS1-4.md). "review" = done by Claude, merged to main 2026-12-09 without a PR; still to be read and understood by both of us.

## M0. Setup
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 0.1 | Folder structure, venv, requirements, git, docs | Claude (setup) | done | 2026-12-07 |
| 0.2 | Create private GitHub repo, push, invite partner | Claude (setup) | done | 2026-12-08 |
| 0.3 | Partner onboarding (TEAM.md §1), `00_check_setup.py` all OK | | todo | |
| 0.4 | Confirm deadline; choose slides tool | both | todo | |

## M1. Data provenance + cleaning
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 1.1 | Data provenance paragraph (MDICP, AEA package, license, .do ≠ paper) | | todo | NOTES §4; write in report |
| 1.2 | `01_clean.py`: main / follow-up / IV samples; $ amount, amount², distance², interactions | Claude | review | all sample sizes match |
| 1.3 | Check missingness of key vars vs Z (hadsex12, covariates) | Claude | review | `06`, p = 0.06 |

## M2. Replication (rubric: 6 pts)
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 2.1 | Table 2 summary stats (both samples) | Claude | review | `02` |
| 2.2 | Table 3 balance (+ joint F-test) | Claude | review | `06` |
| 2.3 | Table 1C attrition at follow-up vs Z | Claude | review | `06`; Z predicts attrition! |
| 2.4 | Table 4 OLS cols 1–5 (+ probit cols optional) | Claude | review | `03`, 121/121 match |
| 2.5 | Figure 3 (attendance by any / amount) | Claude | review | + Fig 4 (binned) |
| 2.6 | Table 6 first stage + F-stats | Claude | review | `04`, exact |
| 2.7 | Table 7 OLS + IV (cols 1–4, 5–8 optional) | Claude | review | `04`, all 8 cols exact |
| 2.8 | Figure 5 (condom purchase by got × HIV) | Claude | review | `04` |
| 2.9 | `replication_check.csv` (paper vs ours, every number) | Claude | review | 481/489 exact |
| 2.10 | Identification + assumptions in English and math | both | todo | Ding Ch 21; write ourselves (video) |

## M3. Robustness (rubric: in Replication)
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 3.1 | .do spec vs published spec (Tables 4, 6, 7) | Claude | review | `05` |
| 3.2 | Zone (VCT center) fixed effects | Claude | review | `05` |
| 3.3 | Cluster by zone (16 clusters) vs village | Claude | review | `05` |
| 3.4 | Drop covariates / simaverage | Claude | review | `05` + leave-one-district-out |

## M4. Re-analysis (rubric: 5 pts)
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 4.1 | Z→D: Neyman diff-in-means, pooled vs stratified by district | Claude | review | `07`; stratified 0.440 (0.022) |
| 4.2 | Z→D: FRT (permute within district) | Claude | review | `07`; also ITT on Y by HIV |
| 4.3 | Z→D: Lin's estimator; compare SEs to paper's | Claude | review | `07`; 0.433 (HC2 0.023) vs paper 0.431 (0.023) |
| 4.4 | Z→D: dose–response by voucher bins (multi-arm Neyman) | | todo | |
| 4.5 | Compliance shares; complier characteristics | Claude | review | `08` |
| 4.6 | D→Y: Wald/LATE with Z = any, by HIV, stratified | Claude | review | `08`; HIV+ not identified (first stage t² ≈ 0.7) |
| 4.7 | TSLS just-identified vs paper's 20-instrument TSLS | Claude | review | `08` |
| 4.8 | Weak-IV-robust inference for HIV+ (FAR; FRT) | Claude | review | `08`; FAR unbounded |
| 4.9 | Incentive vs distance as separate instruments | Claude | review | `08`; voucher-only HIV+ 0.71 (p = 0.38) |
| 4.10 | IV inequalities for `anycond` | Claude | review | `08`; no significant violation |

## M5. Assumption checks / sensitivity
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 5.1 | Randomization: balance, voucher distribution vs theoretical (nurse deviation) | Claude | review | `06`, Fig 2 |
| 5.2 | Exclusion: sensitivity of LATE to direct effect δ | Claude | review | `09` |
| 5.3 | Attrition: does Z predict follow-up? bounds | Claude | review | `09`; +12.2 pts, Lee bounds include 0 |
| 5.4 | SUTVA discussion (couples, village spillovers) | Claude | review | report §3.6: spouses in sample, no household ID |

## M6. Figures and tables (final versions)
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 6.1 | Consistent figure style; export PDF for LaTeX | | todo | |
| 6.2 | LaTeX tables from CSVs | | todo | |

## M7. Report (Overleaf)
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 7.1 | Overleaf project + skeleton with rubric sections | | todo | |
| 7.2 | Introduction | | todo | short |
| 7.3 | Data | | todo | |
| 7.4 | Replication | | todo | |
| 7.5 | Re-analysis | | todo | |
| 7.6 | Conclusion + Contribution | | todo | |
| 7.7 | Code appendix; bibliography | Claude | review | all scripts listed; run_all.sh syncs report/code + figures |
| 7.8 | Full read-through by both | both | todo | |

## M8. Slides + video
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 8.1 | Slide outline (20–30 min, ~15–20 slides) | Philip + Claude | review | `slides/slides_wireframe_v2.pdf` (21 slides, 26.5 min) |
| 8.2 | Slides | Shourya | doing | PowerPoint agent from `slides/POWERPOINT_PROMPT.md` + `slides/assets/` |
| 8.3 | Dry run (each presents the other's part once) | both | todo | |
| 8.4 | Record + check length 20–30 min | both | todo | |
