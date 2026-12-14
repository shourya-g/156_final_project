# Re-analysis results: design-based methods and sensitivity analysis

Detailed notes behind the report's Re-analysis section. Section numbers (4.1, 5.2, ...) match the comments in the scripts. Everything here is produced by `code/07_reanalysis_experiment.py`, `code/08_reanalysis_iv.py` and `code/09_sensitivity.py`, with shared helpers in `code/design.py`. Run `01_clean.py` first. Seed 156. 10,000 FRT draws (5,000 for the FAR-FRT curves).

Numbers in **bold** are ours. "Paper" means the published table.

## Bottom line

**Result 1 survives.** A voucher strongly raises learning one's result.
- Main sample, stratified by district: **+0.440 (SE 0.022)**, FRT p < 0.0001.
- Paper's OLS: 0.431 (0.023).
- Lin adjustment gives **0.433 (0.023)**, and its HC2 SE is as small as the paper's village-clustered SE.
- The effect differs by district: Balaka +0.53, Rumphi +0.45, Mchinji +0.32. In Mchinji, 54% learned their result even without a voucher.

**Result 2 does not survive the simple design.** With one binary instrument (any voucher), the HIV+ effect on condoms cannot be estimated.
- Only 10 HIV+ people drew no voucher, and 2 of them are in Balaka.
- The stratified first stage for HIV+ is **0.31 (SE 0.37)**, with t² ≈ 0.7.
- The Fieller-Anderson-Rubin (FAR) 95% sets, both Neyman and FRT versions, are **unbounded**: the data rule out no effect size.

**HIV-negative conclusion survives everything.**
- LATE on buying any condoms: **−0.076**, 95% CI **[−0.25, 0.10]**.
- Paper IV: −0.069 (0.062).

**Why the paper finds an HIV+ effect.** The paper's estimate needs the distance terms.
- With only the 12 voucher instruments, the HIV+ effect on number of condoms is **0.71 (SE 0.80, p = 0.38)**.
- With all 20 instruments it is 1.39 (p = 0.07).
- The paper's first-stage F of 193 for "got × HIV" mostly reflects HIV status itself (the instruments are interacted with HIV). With the just-identified instruments (any, any × HIV) the first-stage F for got × HIV is only **3.3**.

## Step 5: the voucher as a stratified experiment (07)

**Why stratify (4.1).** P(voucher) is 88% in Balaka and 64% in Rumphi. Condom buying is 40% in Balaka and 10% in Rumphi. The pooled difference in means for buying any condoms is **+0.072**. Within districts it is **0.00** (Balaka) and **−0.05** (Rumphi), and the stratified estimate is **−0.024 (0.040)**. This is Simpson's paradox (Ding Ch 1); see `fig_itt_by_district`. The pooled estimator is wrong here; the stratified one is right.

**ITT in the IV sample (4.1, 4.2)** (`reanalysis_ITT_iv.csv`):

| Group | Effect on D | Effect on any purchase | FRT p (diff / stud. / rank) | Effect on number | FRT p (diff / stud. / rank) |
|---|---|---|---|---|---|
| HIV− (956) | 0.441 (0.042) | −0.033 (0.040) | .40 / .41 / .22 | −0.028 (0.155) | .87 / .86 / .38 |
| HIV+ (52) | 0.307 (0.366) | 0.336 (0.094)\* | **.38 / .38 / .39** | 1.407 (0.453)\* | **.22 / .16 / .26** |

\*Neyman SE unreliable (`se_unreliable`): Balaka has only 2 unvouchered HIV+ people, both with Y = 0.

The normal approximation would call the HIV+ effects highly significant (t ≈ 3.6 and 3.1). The FRT, which does not rely on large samples, says they are not. This is the key reason to use the FRT here.

**Lin (4.3).**
- Main sample: **0.433 (HC2 SE 0.023)**, against unadjusted stratified 0.440 (0.022) and the paper's clustered 0.431 (0.023).
- HIV−, any purchase: **−0.016 (0.039)**.
- HIV+ with 5 covariates is flagged unreliable, because 10 controls cannot support a separate regression.

## Step 6: noncompliance and IV (08)

**Compliance types (4.5), HIV−:** compliers **44%**, always-takers **38%**, never-takers **18%**. Compliers resemble everyone: 41% male vs 45%, age 36.9 vs 36.4, but slightly less educated (3.0 vs 3.4 years). For HIV+, the complier means are impossible (for example, −73% male). That is a symptom of the weak first stage.

**LATE (4.6)** (`reanalysis_late.csv`):

| Group | Outcome | LATE | Delta-method CI | Bootstrap CI |
|---|---|---|---|---|
| HIV− | any purchase | −0.076 | [−0.25, 0.10] | [−0.25, 0.10] |
| HIV− | number | −0.063 | [−0.75, 0.62] | [−0.74, 0.64] |
| HIV+ | any purchase | 1.09 (> 1 is impossible) | not valid | [−14, 16] |
| HIV+ | number | 4.58 | not valid | [−60, 62] |

**TSLS (4.7)** (`reanalysis_tsls.csv`; Table 7 controls, village-clustered):

| Instruments | HIV+ effect on number (SE, p) | F for got × HIV |
|---|---|---|
| Paper, 20 instruments | 1.386 (0.750, p = 0.07) | 193 |
| any, any × HIV | **1.540 (1.174, p = 0.20)** | **3.3** |

The point estimate is similar, but there is far less information.

**FAR (4.8).**
- HIV−: [−0.25, 0.10] (any purchase) and [−0.72, 0.65] (number). These are the same as the delta-method intervals, as expected with a strong instrument.
- HIV+: unbounded in both versions. See `fig_far_hivpos`: the FRT p-value stays above 0.05 for every candidate effect.

**Which instruments matter (4.9)** (`reanalysis_instrument_sets.csv`), HIV+ effect on number of condoms:
- All 20: 1.39 (p = 0.07)
- Voucher terms only: **0.71 (p = 0.38)**
- Distance terms only: 3.97 (p = 0.24), with F = 1.3, i.e. weak

So the voucher alone doesn't produce the result, and distance alone is too weak to estimate it. Only the combination gives p = 0.07.

**IV inequalities (4.10).** All four hold comfortably for HIV− and for the full sample (z ≥ 4.5). For HIV+, (D−1)Y = −0.041 (0.028), one-sided p = 0.08. That is not a significant violation, and it is computed on tiny cells.

## Sensitivity (09)

**Exclusion (5.2).** For HIV−, a direct voucher effect of about −0.06 on purchase probability among non-compliers would be needed to hide a positive LATE. See `fig_exclusion_sensitivity`. For HIV+ the LATE is not identified with this instrument, so that row of the table is illustrative only.

**Attrition (5.3).**
- The voucher raises re-interview rates by **12.2 pts (SE 2.7, FRT p < 0.001)** among all eligible people, and by 12.2 pts among sexually active HIV− people.
- For HIV+ the estimate is 6.9 pts (SE 21 pts, n = 88): uninformative.
- Lee bounds on the ITT among always-responders, HIV−:
  - any purchase **[−0.154, 0.027]**
  - number **[−0.58, 0.20]**
- Both include 0, so attrition does not change the HIV− null.

## For the report: how our results differ from the paper and why

1. **Different estimand.** One binary instrument identifies the LATE for "voucher compliers". The paper's 20 instruments give a weighted average over compliers of the amount and the distance.
2. **Stratification.** District is a stratum. The paper's Rumphi dummy also handles it, so both are valid, but a pooled comparison is not.
3. **Inference.** We use design-based inference at the person level, because the voucher was drawn per person. The paper clusters by village. For n = 52 the FRT is the trustworthy test.
4. **Information.** For HIV+, the binary voucher has almost no first stage. The paper's precision comes from the amount and distance terms and their interactions. Many instruments relative to 52 people also pull 2SLS toward OLS.
5. **Agreement.** For HIV−, every method gives no effect, and the paper's −0.069 sits inside our CI.
