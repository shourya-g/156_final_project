# Results: Steps 1–4 (data, replication, robustness, assumption checks)

Written for both team members, as the basis for the report's Data and Replication sections
and the video. Everything here is produced by `./run_all.sh` (scripts `code/01`–`06`, `99`).
Numbers in **bold** are ours; "paper" = published table.

## Bottom line

- **We replicate the paper essentially exactly.** 481 of 489 published numbers match to the
  printed decimal (`output/tables/replication_check.csv`). The 8 exceptions are explained
  below; none changes any conclusion.
- **Result 1 (vouchers → learning HIV status) is very robust**: about +0.43 for any voucher,
  stable across every robustness check.
- **Result 2 (learning HIV+ status → condoms) is fragile**: the point estimate is stable
  (≈ 1.3–1.4 more condoms for HIV+ people) but the p-value ranges from 0.03 to 0.12
  depending on reasonable choices, and it rests on 52 HIV+ people (19 who did not learn).
- **Two new assumption concerns** the paper does not discuss: (a) the voucher lottery was
  not followed as planned (too few zeros, especially in Rumphi), and (b) the voucher affects
  who is re-interviewed at follow-up (differential attrition), so the IV sample is not a
  fully randomized subsample.

## Step 1 — Data (`01_clean.py`, `02_summary_stats.py`)

- Samples rebuilt with the .do rule: **2,812** main, **119** villages, **16** results
  centers, **2,021** eligible for follow-up (Balaka + Rumphi), **1,524** re-interviewed,
  **1,008** in the IV sample (re-interviewed and sexually active in 2004), **52** HIV+ there.
  All match the paper.
- Table 1A: all 6 numbers match (78% / 72% panel retention, 91% accept testing, 75% follow-up).
- Table 1B col 1 matches. Col 2 is "close" only: it uses a belief variable `likenow` that is
  **not in the public data**; we approximate it from `a8` (prior belief of infection).
- Table 2: all means/SDs match to the printed decimal except two rounding-level gaps
  (age SD 13.65 vs 13.66; one follow-up mean 0.373 vs 0.372).
- Interpretation: typical respondent is 33 years old with 3.6 years of schooling; HIV
  prevalence 6.3%; mean voucher $1.01 (~ a day's wage); 69% learned their result overall but
  only **34%** without a voucher; 24% bought condoms at follow-up.

## Step 2 — Main results (`03_replicate_table4.py`, `04_replicate_iv.py`)

**Table 4 (121/121 numbers match, incl. probit columns).** Any voucher raises the share
learning their result by **0.431** (SE 0.023) — from 34% to 79%. Each extra dollar adds
**0.091**; the effect is concave (amount² = −0.063). Distance lowers attendance (−0.076 per
km, with a positive square), but "over 1.5 km" is **−0.037 (SE 0.023), not significant**.
HIV+ people are 5.5 points less likely to learn their result.

**Table 6 (94/94 match).** First-stage F-statistics **74.98** and **193.29** reproduce exactly:
they are the village-clustered joint F-tests of all 20 excluded instruments.

**Table 7 (56/56 match).** Reading guide: "Got results" = effect for HIV-negatives;
"Got × HIV" = extra effect for HIV-positives; the HIV+ effect is the sum.

| Outcome | HIV− effect (IV) | HIV+ effect (IV) = sum | p (HIV+) |
|---|---|---|---|
| Bought any condoms | −0.069 (0.062) | **0.180** (0.170) | 0.30 |
| Number of condoms | −0.303 (0.285) | **1.386** (0.750) | 0.07 |
| Reported buying condoms | 0.017 (0.050) | −0.010 (0.076) | 0.90 |
| Reported sex | −0.004 (0.060) | −0.084 (0.210) | 0.69 |

The often-quoted "+1.689" is the HIV+ *minus* HIV− difference, not the HIV+ effect itself.

Figures: `fig3_attendance_by_incentive` (Figure 3), `fig4_attendance_by_distance` (simplified
Figure 4: binned means instead of the Fan regression), `fig5_condoms_by_learning_and_hiv`
(Figure 5; panel A = .do-file sample, panel B = sample in the paper's figure note).

## Step 3 — Robustness (`05_robustness.py`, `output/tables/robustness.csv`, `fig_robustness`)

| Variant | Any voucher → learned (T4 c3) | HIV+ effect on # condoms (T7 c4) |
|---|---|---|
| A. Published spec | 0.218 (0.029) | 1.39 (0.75), p = 0.07 |
| B. Results-center fixed effects | 0.212 (0.030) | 1.35 (0.78), p = 0.09 |
| C. Cluster by center | 0.218 (0.024) [16 clusters] | 1.39 (0.78), p = 0.12 [9 clusters] |
| D. No covariates | 0.222 (0.029) | 1.32 (0.80), p = 0.10 |
| E. Author's .do spec (12 instruments) | — (different parameter) | 1.44 (0.66), p = 0.03 |
| F. Leave one district out | 0.20–0.24 | — |

- Result 1 barely moves. Dropping covariates changes almost nothing, which is what
  randomization predicts (covariates only add precision).
- Result 2's point estimate is stable, but significance depends on the specification. With
  only 9 clusters (C), clustered SEs are unreliable, so we treat C as indicative.
- Not reproducible with public data: "exclude centers > 9 km" (they were moved before data
  collection; max distance 5.2 km) and "exclude deviating nurses" (no nurse ID).

## Step 4 — Assumption checks (`06_assumption_checks.py`)

**1. Balance (Table 3; 89/91 match).** Two published coefficients have the same size as ours
but the opposite sign (HIV ~ distance, education ~ amount) — almost certainly lost minus
signs in the manuscript. New: our joint F-test of all five randomized terms is borderline
for **male (p = 0.050)** and **age (p = 0.045; voucher recipients are ~2 years older)**, and
fine for the other five covariates. Mild, but consistent with check 4 below. (Note: the
paper prints *** on the age coefficient, but 2.034/0.993 gives p ≈ 0.04, i.e. **.)

**2. Balance after attrition (IV sample, n = 1,008).** Joint tests p = 0.13–0.66 except
**education (p = 0.024)**. Randomization only guarantees balance in the full sample.

**3. Attrition (Table 1C; 16/16 match).** The paper concludes incentives "have no significant
direct effect" on attrition — true *conditional on `got`*. But `got` is itself caused by the
voucher (a "bad control"). Without it, **any voucher raises the re-interview rate by 12.4
points (SE 0.046); the joint test is F = 3.81, p = 0.005**. Within district: Balaka 76% vs
62%, Rumphi 80% vs 70%. HIV+ people are re-interviewed less (58% vs 77%). So the follow-up
sample over-represents people who learned their results, and its composition depends on Z.
→ This threatens the IV estimates (selection after treatment). Natural re-analysis link:
Ding Ch 26 (principal stratification, "truncation by death"), bounds.

**4. Was the voucher lottery followed?** No — far fewer zero vouchers than planned:

| District | Planned zeros | Actual zeros | Planned mean | Actual mean | KS p |
|---|---|---|---|---|---|
| Mchinji | 21% | 17% | $0.85 | $0.99 | < 0.001 |
| Balaka | 21% | 12% | $0.85 | $1.10 | < 0.001 |
| Rumphi | 50% | 36% | $0.66 | $0.92 | < 0.001 |

We reproduce the paper's "+$0.22" gap (footnote 5). The paper says this is probably
harmless; balance (check 1) is mostly fine, but if nurses chose *who* got a re-draw, the
randomization assumption fails for exactly the variable everything relies on. Worth a
paragraph in the report and a design-based re-analysis (randomization tests within district).

**5. Missing `hadsex12`** (defines the IV sample; 12.9% missing in follow-up): joint test that
the randomized variables predict missingness, p = 0.060 — borderline; mention as a caveat.

**First-stage strength** (from Table 6): F = 75 and 193 — strong overall. But the HIV+ part of
the first stage relies on 52 people, so the "strength" for the HIV+ effect is much weaker
than these F's suggest (→ re-analysis: weak-IV-robust FAR interval, Ding §21.4.2).

## What this means for the re-analysis (Steps 5–6)

1. Treat the voucher as a **stratified randomized experiment** (strata = district, since
   P(voucher) differs: 83/88/64%) — Neyman, stratified estimator, FRT within district, Lin.
2. Ask whether the **HIV+ condom effect survives a simple, just-identified IV** (Z = any
   voucher) with weak-IV-robust inference — it rests on 19 vs 33 people.
3. Take **differential attrition** seriously: bounds or a principal-stratification view.
4. Exclusion-restriction sensitivity (direct effect of the cash).
