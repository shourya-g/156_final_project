# Plan / Task Board

Status: `todo` · `doing` · `review` (PR open) · `done`. Owners: fill in (A = ___, B = ___).
Update only your own rows; add rows as needed. **Deadline: Sunday 2026-12-13.**

## Schedule (4 days)
| Day | Code | Writing / video |
|---|---|---|
| Wed 12-09 | Step 5: experiment re-analysis (4.1–4.3) | Both read RESULTS_STEPS1-4.md; Philip sets up; draft assumptions (2.10) |
| Thu 12-10 | Step 6: IV re-analysis (4.5–4.8) + sensitivity (5.2, 5.3) | Overleaf skeleton; write Data + Replication |
| Fri 12-11 | Final figures + LaTeX tables (M6); nice-to-haves only if time | Write Re-analysis, Intro, Conclusion; slide outline |
| Sat 12-12 | Code appendix; final `./run_all.sh` check | Full report read-through; slides; dry run |
| Sun 12-13 | — | Record video (20–30 min, both); final edits; **submit** |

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
| 4.1 | Z→D: Neyman diff-in-means, pooled vs stratified by district | | todo | Ch 4 Thm 4.1 p.70; Ch 5 p.85–98 |
| 4.2 | Z→D: FRT (permute within district) | | todo | Ch 3 p.51–54; Ch 5 |
| 4.3 | Z→D: Lin's estimator; compare SEs to paper's | | todo | Ch 6 p.111–117 |
| 4.4 | Z→D: dose–response by voucher bins (multi-arm Neyman) | | todo | |
| 4.5 | Z→D (D→Y context): compliance shares π_c, π_a, π_n; complier characteristics | | todo | Ch 21–22 p.328 |
| 4.6 | D→Y: Wald/LATE with Z = any, by HIV status (stratified by district) | | todo | Thm 21.1 p.310 |
| 4.7 | D→Y: TSLS just-identified vs paper's many-instrument TSLS | | todo | Ch 23 p.347–350 |
| 4.8 | D→Y: weak-IV-robust inference for HIV+ (FAR interval; FRT on ITT) | | todo | Sec 21.4.2 p.314–316 |
| 4.9 | Incentive vs distance as separate instruments (different compliers) | | todo | |
| 4.10 | IV inequalities for binary outcome `anycond` | | todo | Thm 22.2 p.330 |

## M5. Assumption checks / sensitivity
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 5.1 | Randomization: balance, voucher distribution vs theoretical (nurse deviation) | Claude | review | `06`, Fig 2 |
| 5.2 | Exclusion: sensitivity of LATE to a direct effect δ of the incentive | | todo | |
| 5.3 | Attrition: does Z predict follow-up? simple bounds | Claude / ___ | doing | Z predicts follow-up (p=0.005); bounds = re-analysis |
| 5.4 | SUTVA discussion (couples, village spillovers) | | todo | Ch 2 p.41–46 |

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
| 7.7 | Code appendix; bibliography | | todo | |
| 7.8 | Full read-through by both | both | todo | |

## M8. Slides + video
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 8.1 | Slide outline (20–30 min, ~15–20 slides) | | todo | |
| 8.2 | Slides | | todo | |
| 8.3 | Dry run (each presents the other's part once) | both | todo | |
| 8.4 | Record + check length 20–30 min | both | todo | |
