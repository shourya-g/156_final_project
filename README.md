# Do Cash Incentives to Learn One's HIV Status Change Behavior?
### A Replication and Design-Based Re-analysis of Thornton (2008)

Final project for STAT 156: Causal Inference (UC Berkeley, Fall 2026).
Report: [`report/main.pdf`](report/main.pdf)

> Thornton, R. L. (2008). "The Demand for, and Impact of, Learning HIV Status."
> *American Economic Review* 98(5): 1829–1863. doi:[10.1257/aer.98.5.1829](https://doi.org/10.1257/aer.98.5.1829)

## Abstract

Thornton (2008) randomized cash vouchers for learning one's HIV test result in rural Malawi.
She used the vouchers, together with randomized distances to the results centers, as
instruments to estimate the effect of learning one's HIV status on condom purchases.

**Replication.** Using the public replication data, we reproduce 481 of the 489 published
numbers we compared, to the printed precision. These include the first-stage F-statistics
(74.98 and 193.29) and every coefficient in the main IV table.

**Re-analysis.** We then re-analyze the experiment with design-based tools from Ding (2024):
- stratified Neyman estimation, Fisher randomization tests, and Lin's covariate adjustment;
- the Wald/LATE estimator with one binary instrument;
- Fieller–Anderson–Rubin confidence sets and IV inequalities;
- sensitivity to violations of the exclusion restriction, and Lee bounds for attrition.

**Findings.**
- The demand result is very robust. Any voucher raises the share who learn their result by
  0.44, from about 34% to 79%.
- The behavioral result for HIV-negative people (no effect) is also robust.
- The headline result for the 52 HIV-positive people is not. With one binary instrument the
  first stage is too weak to estimate the effect: the 95% Fieller–Anderson–Rubin set is
  unbounded. The paper's estimate depends on combining the voucher and distance instruments.

## Main results

| Question | Paper | Our re-analysis | Agree? |
|---|---|---|---|
| Effect of any voucher on learning one's result | 0.431 (0.023) | 0.440 (0.022), stratified; FRT p < 0.0001 | Yes |
| Effect of learning, HIV-negative, bought any condoms | −0.069 (0.062) | LATE −0.076, 95% CI [−0.25, 0.10] | Yes |
| Effect of learning, HIV-positive, number of condoms | 1.39 (0.75), p = 0.07 | Not identified with one binary instrument; FAR set unbounded | No |
| Effect of voucher on being re-interviewed | — | +12.2 points (SE 2.7), FRT p < 0.001 | — |

The paper's HIV-positive effect is the sum Got + Got×HIV = −0.30 + 1.69 = 1.39. The printed
1.689 is the HIV-positive minus HIV-negative difference.

## Reproducing the results

Requires Python 3.12 (3.11–3.13 should also work).

```bash
git clone https://github.com/shourya-g/156_final_project.git
cd 156_final_project
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
./run_all.sh          # about 80 seconds
```

`run_all.sh` runs every script in `code/` in order. It writes all tables to `output/tables/`
(CSV) and all figures to `output/figures/` (PDF and PNG). All random procedures use seed 156.

The original AEA replication package is included in `data/raw/113268-V1/` and is never
modified. `code/01_clean.py` builds the analysis samples from it.

## Repository structure

```
code/                 analysis scripts, run in numbered order
  utils.py            shared helpers: clustered OLS/2SLS matching Stata, tables, figures
  design.py           design-based estimators: Neyman, stratified Neyman, FRT, Lin
data/raw/113268-V1/   original AEA replication package (read-only)
data/clean/           analysis datasets (generated)
output/tables/        all tables as CSV, including replication_check.csv
output/figures/       all figures (PDF and PNG)
report/               LaTeX source and PDF of the report
slides/               presentation figure assets
docs/                 detailed results notes for the replication and re-analysis
```

| Script | Produces |
|---|---|
| `00_check_setup.py` | Checks packages, raw files and sample sizes |
| `01_clean.py` | Analysis samples, following the author's `.do` file |
| `02_summary_stats.py` | Tables 1A–1C and 2 |
| `03_replicate_table4.py` | Table 4 (OLS and probit), Figures 3–4 |
| `04_replicate_iv.py` | Tables 6–7, the HIV-positive effect, Figure 5 |
| `05_robustness.py` | Robustness variants (zone fixed effects, clustering, covariates, dropping districts) |
| `06_assumption_checks.py` | Table 3 balance, attrition, deviation from the voucher lottery |
| `07_reanalysis_experiment.py` | Stratified Neyman, Fisher randomization tests, Lin's estimator |
| `08_reanalysis_iv.py` | Compliance types, LATE, TSLS, FAR sets, instrument sets, IV inequalities |
| `09_sensitivity.py` | Exclusion-restriction sensitivity, attrition, Lee bounds |
| `99_collect_replication_check.py` | Every paper-vs-ours comparison in one table |

`output/tables/replication_check.csv` lists every published number we compared, our value,
and whether it matches. The few differences are explained in
[`docs/replication_results.md`](docs/replication_results.md); we did not adjust any code to
force a match.

## References

- Thornton, R. L. (2008). The demand for, and impact of, learning HIV status. *American
  Economic Review* 98(5): 1829–1863.
- Ding, P. (2024). *A First Course in Causal Inference*. CRC Press.
  [arXiv:2305.18793](https://arxiv.org/abs/2305.18793)
- Thornton, R. L. Replication package, openICPSR project 113268.
  doi:[10.3886/E113268V1](https://doi.org/10.3886/E113268V1)

## License and attribution

The original data and code in `data/raw/113268-V1/` are © 2008 American Economic
Association. The data are under CC BY 4.0 and the code under BSD-3; see
`data/raw/113268-V1/LICENSE.txt`.
