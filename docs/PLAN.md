# Plan / Task Board

Status: `todo` · `doing` · `review` (PR open) · `done`. Owners: fill in (A = ___, B = ___).
Update only your own rows; add rows as needed. Deadline: **TBD** (fill in).

**Re-analysis question (proposed):** *How much of Thornton's two conclusions survive simple,
design-based methods from STAT 156?* (1) The incentive effect on learning status, analyzed
as a stratified randomized experiment; (2) the effect of learning HIV-positive status on
condom purchases, analyzed with a just-identified Wald/LATE estimator, weak-IV-robust
inference, IV inequalities, and sensitivity to violations of the exclusion restriction.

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
| 1.1 | Data provenance paragraph (MDICP, AEA package, license, .do ≠ paper) | | todo | NOTES §4 |
| 1.2 | `01_clean.py`: main / follow-up / IV samples; $ amount, amount², distance², interactions | | todo | |
| 1.3 | Check missingness of key vars vs Z (hadsex12, covariates) | | todo | |

## M2. Replication (rubric: 6 pts)
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 2.1 | Table 2 summary stats (both samples) | | todo | |
| 2.2 | Table 3 balance (+ joint F-test) | | todo | |
| 2.3 | Table 1C attrition at follow-up vs Z | | todo | |
| 2.4 | Table 4 OLS cols 1–5 (+ probit cols optional) | | todo | |
| 2.5 | Figure 3 (attendance by any / amount) | | todo | |
| 2.6 | Table 6 first stage + F-stats | | todo | open Q2 in NOTES |
| 2.7 | Table 7 OLS + IV (cols 1–4, 5–8 optional) | | todo | |
| 2.8 | Figure 5 (condom purchase by got × HIV) | | todo | |
| 2.9 | `replication_check.csv` (paper vs ours, every number) | | todo | |
| 2.10 | Identification + assumptions in English and math | | todo | Ding Ch 21 |

## M3. Robustness (rubric: in Replication)
| # | Task | Owner | Status | Notes |
|---|---|---|---|---|
| 3.1 | .do spec vs published spec (Tables 4, 6, 7) | | todo | |
| 3.2 | Zone (VCT center) fixed effects | | todo | paper fn. 10 |
| 3.3 | Cluster by zone (16 clusters) vs village | | todo | |
| 3.4 | Drop covariates / simaverage | | todo | |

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
| 5.1 | Randomization: balance, voucher distribution vs theoretical (nurse deviation) | | todo | Figure 2 data |
| 5.2 | Exclusion: sensitivity of LATE to a direct effect δ of the incentive | | todo | |
| 5.3 | Attrition: does Z predict follow-up? simple bounds | | todo | Ch 26 (optional) |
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
