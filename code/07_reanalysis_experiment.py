"""
07_reanalysis_experiment.py — re-analysis, part 1: the voucher as a stratified randomized
experiment (PLAN 4.1, 4.2, 4.3).

What:
  4.1 Neyman difference in means for the effect of any voucher (Z = `any`) on learning
      one's result (D = `got`): pooled (one completely randomized experiment) vs stratified
      by district. Also the intention-to-treat (ITT) effects of Z on condom purchases
      (Y = `anycond`, `numcond`) in the IV sample, by HIV status; 08 divides these by the
      effect on D to get the LATE.
  4.2 Fisher randomization tests (FRT) of the sharp null "the voucher changes nobody's
      outcome", re-drawing vouchers within district, 10,000 draws, seed 156. Three test
      statistics: stratified difference in means, studentized version, stratified ranks.
  4.3 Lin's covariate-adjusted estimator (HC2 SE), and how its SE compares with the
      paper's village-clustered regression SE (Table 4 col 1: 0.431, SE 0.023).
Why:  the voucher was randomized per person, so the simplest course methods apply directly
      and need no regression model. The plain pooled comparison is wrong here because
      P(voucher) differs by district (Mchinji 83%, Balaka 88%, Rumphi 64%): district is a
      stratum. The FRT gives valid p-values even for the 52 HIV-positive people, where
      large-sample SEs are unreliable (only 10 of them drew no voucher).
      Inference is at the person level because the voucher was drawn per person; the
      paper clusters by village (a more conservative choice for the replication).
Textbook (Ding; PDF pages): FRT Ch 3 p.51-54; Neyman Theorem 4.1 p.70; stratified
      experiments Ch 5 p.85-98; Lin Ch 6 p.111-117; studentized FRT Ch 8.
Input:  data/clean/analysis_main.csv (from 01_clean.py); helpers in design.py, utils.py
Output: output/tables/reanalysis_ZtoD.csv, reanalysis_ITT_iv.csv, reanalysis_lin.csv,
        output/figures/fig_itt_by_district.pdf/.png
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from design import frt, lin, neyman, neyman_strat
from utils import BLUE, GRAY, ORANGE, TABLES, load_clean, regress, save_fig, set_plot_style

SEED = 156
main = load_clean("main")
iv = load_clean("iv")
pd.set_option("display.width", 200)
TABLES.mkdir(parents=True, exist_ok=True)

# ================================================================== 4.1 + 4.2: Z -> D, main sample
print("4.1/4.2  Effect of any voucher on learning one's HIV result (main sample, n = 2,812)")
rows = []
pooled, pooled_se = neyman(main.got, main["any"])
strat, strat_se, _ = neyman_strat(main.got, main["any"], main.district)
p = frt(main.got, main["any"], main.district, seed=SEED)
rows.append({"sample": "Main (3 districts)", "estimator": "Pooled (CRE)", "estimate": pooled,
             "se": pooled_se, "n": len(main)})
rows.append({"sample": "Main (3 districts)", "estimator": "Stratified by district",
             "estimate": strat, "se": strat_se, "n": len(main), **p})
for name, g in main.groupby("district"):
    t, se = neyman(g.got, g["any"])
    rows.append({"sample": name, "estimator": "Within district", "estimate": t, "se": se,
                 "n": len(g), "share_voucher": g["any"].mean(),
                 "got_if_no_voucher": g.loc[g["any"] == 0, "got"].mean(),
                 "got_if_voucher": g.loc[g["any"] == 1, "got"].mean()})
# paper's regression for comparison (Table 4 col 1: 0.431, clustered SE 0.023)
r = regress(main, "got", ["any", "male", "hiv2004", "age", "age2", "rumphi", "balaka"])
rows.append({"sample": "Main (3 districts)", "estimator": "Paper Table 4 col 1 (OLS, clustered)",
             "estimate": r.params["any"], "se": r.std_errors["any"], "n": int(r.nobs)})
zd = pd.DataFrame(rows)
zd.to_csv(TABLES / "reanalysis_ZtoD.csv", index=False)
print(zd.round(3).to_string(index=False))

# ================================================================== 4.1 + 4.2: ITT, IV sample
# IV sample = Balaka + Rumphi, re-interviewed, sexually active (n = 1,008). Note: this sample
# is itself affected by the voucher (differential attrition, see 06 and 09).
print("\n4.1/4.2  ITT of any voucher in the IV sample, by HIV status (strata = district)")
groups = {"All (n=1,008)": iv, "HIV-negative": iv[iv.hiv2004 == 0], "HIV-positive": iv[iv.hiv2004 == 1]}
outcomes = {"got": "D: learned result", "anycond": "Y: bought any condoms",
            "numcond": "Y: number of condoms"}
rows = []
for gname, g in groups.items():
    cells = g.groupby(["district", "any"]).size()
    for y, ylab in outcomes.items():
        t_p, se_p = neyman(g[y], g["any"])
        t_s, se_s, small = neyman_strat(g[y], g["any"], g.district)
        p = frt(g[y], g["any"], g.district, seed=SEED)
        rows.append({"group": gname, "outcome": ylab, "n": len(g),
                     "n_no_voucher": int((g["any"] == 0).sum()),
                     "smallest_cell": int(cells.min()),
                     "pooled": t_p, "pooled_se": se_p,
                     "stratified": t_s, "stratified_se": se_s,
                     "ci_low": t_s - 1.96 * se_s, "ci_high": t_s + 1.96 * se_s,
                     "se_unreliable": small, **p})
itt = pd.DataFrame(rows)
itt.to_csv(TABLES / "reanalysis_ITT_iv.csv", index=False)
print(itt[["group", "outcome", "n_no_voucher", "pooled", "stratified", "stratified_se",
           "p_diff", "p_studentized", "p_rank", "se_unreliable"]].round(3).to_string(index=False))

# ================================================================== 4.3 Lin's estimator
# Covariates: the paper's controls (male, HIV, age, age^2) plus district dummies. With the
# district dummies alone, Lin's estimator equals the stratified estimator above.
print("\n4.3  Lin's estimator (HC2 SE) vs unadjusted and vs the paper's clustered SE")
COVS = {"district dummies only": ["rumphi", "balaka"],
        "district + paper controls": ["rumphi", "balaka", "male", "hiv2004", "age", "age2"]}
rows = []
for cname, cov in COVS.items():
    d = main.dropna(subset=cov)
    t, se = lin(d.got, d["any"], d[cov])
    rows.append({"outcome": "D: learned result (main sample)", "covariates": cname,
                 "estimate": t, "se_HC2": se, "n": len(d)})
for gname in ["HIV-negative", "HIV-positive"]:
    g = groups[gname]
    for y in ["anycond", "numcond"]:
        for cname, cov in {"district only": ["rumphi"],
                           "district + paper controls": ["rumphi", "male", "age", "age2",
                                                         "simaverage"]}.items():
            t, se = lin(g[y], g["any"], g[cov])
            n0 = int((g["any"] == 0).sum())
            rows.append({"outcome": f"{outcomes[y]} ({gname})", "covariates": cname,
                         "estimate": t, "se_HC2": se, "n": len(g),
                         "note": "unreliable: few unvouchered people per covariate"
                         if n0 < 2 * (len(cov) + 1) else ""})
lin_df = pd.DataFrame(rows)
lin_df.to_csv(TABLES / "reanalysis_lin.csv", index=False)
print(lin_df.round(3).to_string(index=False))
print(f"   paper (clustered by village): {r.params['any']:.3f} (SE {r.std_errors['any']:.3f})")

# ================================================================== figure: Simpson's paradox
# Share buying condoms by voucher, pooled and within each district (IV sample).
set_plot_style()
fig, ax = plt.subplots(figsize=(6.2, 3.4))
labels = ["Pooled", "Balaka", "Rumphi"]
data = [iv] + [iv[iv.district == k] for k in ["Balaka", "Rumphi"]]
x = np.arange(3)
for off, zval, col, lab in [(-0.18, 0, GRAY, "No voucher"), (0.18, 1, BLUE, "Any voucher")]:
    means = [d.loc[d["any"] == zval, "anycond"].mean() for d in data]
    ns = [int((d["any"] == zval).sum()) for d in data]
    ax.bar(x + off, means, width=0.36, color=col, label=lab)
    for xi, m_, n_ in zip(x + off, means, ns):
        ax.text(xi, m_ + 0.01, f"n={n_}", ha="center", fontsize=7)
ax.set_xticks(x, labels)
ax.set_ylabel("Share buying condoms at follow-up")
ax.set_title("Voucher vs condom purchase: pooled vs within district")
ax.legend()
save_fig(fig, "fig_itt_by_district")
print("\nSaved tables reanalysis_ZtoD / reanalysis_ITT_iv / reanalysis_lin and fig_itt_by_district")
