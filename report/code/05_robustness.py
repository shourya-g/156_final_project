"""
05_robustness.py — robustness checks for the two main results (Step 3).

What: re-estimates the key numbers under alternative but reasonable choices:
        Result 1 (Table 4): effect of any incentive, amount, and distance on learning results
        Result 2 (Table 7): IV effect of learning HIV status on condoms (HIV- and HIV+)
      Variants:
        A. published specification (baseline)
        B. results-center (zone) fixed effects — paper footnote 10 says "not shown"
        C. SEs clustered by results center (16 clusters) instead of village — footnote 10
        D. no covariates (only randomized variables + district dummies / design controls)
        E. the author's .do-file specification (older version: no amount^2, `under` instead
           of distance terms in the instrument set)
        F. leave one district out (Table 4 only)
Why:  rubric asks for a robustness check. B and C are checks the paper mentions but does not
      show. D is a randomization logic check: if Z is truly random, dropping covariates
      should change estimates little (they only add precision). E documents the gap between
      the posted code and the published tables. Note for C: with only 16 clusters,
      cluster-robust SEs can be unreliable (too small); treat as indicative.
Not possible with the public data: "exclude centers > 9 km" (they were re-sited before data
      collection; max distance is 5.2 km) and "drop nurses who deviated" (no nurse ID).
Input:  data/clean/analysis_main.csv
Output: output/tables/robustness.csv, output/figures/fig_robustness.pdf
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from utils import BLUE, GRAY, ORANGE, TABLES, load_clean, regress, save_fig, set_plot_style

main = load_clean("main")
iv = load_clean("iv")
rows = []


def record(result, variant, model, res, term, est=None, se=None):
    """Store one estimate. If est/se are given (e.g. a sum of coefficients), use them."""
    if est is None:
        est, se = res.params[term], res.std_errors[term]
    p = 2 * stats.t.sf(abs(est / se), res.n_clusters - 1)
    rows.append(dict(result=result, variant=variant, model=model, term=term, coef=est, se=se,
                     p=p, ci_low=est - 1.96 * se, ci_high=est + 1.96 * se, n=int(res.nobs),
                     clusters=res.n_clusters))


# ================================================================== Result 1: Table 4
C4 = ["male", "hiv2004", "age", "age2", "rumphi", "balaka"]
C4_NODIST = ["male", "hiv2004", "age", "age2"]           # for zone FE (district collinear)
COL3 = ["any", "amount", "amount2"]
COL4 = COL3 + ["dist", "dist2", "simaverage"]
COL5 = COL3 + ["over", "simaverage"]
variants4 = {
    "A. Published spec": dict(x3=COL3 + C4, x4=COL4 + C4, x5=COL5 + C4),
    # simaverage is (almost) constant within a zone, so the zone dummies absorb it: drop it.
    "B. Zone fixed effects": dict(x3=COL3 + C4_NODIST, x4=COL3 + ["dist", "dist2"] + C4_NODIST,
                                  x5=COL3 + ["over"] + C4_NODIST, fe="zone"),
    "C. Cluster by zone (16)": dict(x3=COL3 + C4, x4=COL4 + C4, x5=COL5 + C4, cluster="zone"),
    "D. No covariates": dict(x3=COL3 + ["rumphi", "balaka"],
                             x4=COL4 + ["rumphi", "balaka"], x5=COL5 + ["rumphi", "balaka"]),
}
for v, spec in variants4.items():
    kw = dict(cluster=spec.get("cluster", "villnum"), fe=spec.get("fe"))
    r3 = regress(main, "got", spec["x3"], **kw)
    r4 = regress(main, "got", spec["x4"], **kw)
    r5 = regress(main, "got", spec["x5"], **kw)
    record("T4", v, "col 3", r3, "any")
    record("T4", v, "col 3", r3, "amount")
    record("T4", v, "col 4", r4, "dist")
    record("T4", v, "col 5", r5, "over")

# E. the .do-file version of Table 4 (lines 161-169): no amount^2 anywhere
r = regress(main, "got", ["any", "amount"] + C4)
record("T4", "E. .do-file spec", "col 3 (.do: no amount^2)", r, "any")
record("T4", "E. .do-file spec", "col 3 (.do: no amount^2)", r, "amount")
r = regress(main, "got", ["any", "amount", "dist", "dist2", "simaverage"] + C4)
record("T4", "E. .do-file spec", "col 4 (.do: no amount^2)", r, "dist")
r = regress(main, "got", ["any", "amount", "over", "simaverage"] + C4)
record("T4", "E. .do-file spec", "col 5 (.do: no amount^2)", r, "over")

# F. leave one district out
for dropped in ["Mchinji", "Balaka", "Rumphi"]:
    sub = main[main.district != dropped]
    # Two districts remain -> one district dummy (the other district is the baseline).
    dummies = [c for c in ["rumphi", "balaka"] if sub[c].nunique() > 1][:1]
    ctrl = ["male", "hiv2004", "age", "age2"] + dummies
    r3 = regress(sub, "got", COL3 + ctrl)
    record("T4", f"F. Drop {dropped}", "col 3", r3, "any")
    record("T4", f"F. Drop {dropped}", "col 3", r3, "amount")
    r4 = regress(sub, "got", COL4 + ctrl)
    record("T4", f"F. Drop {dropped}", "col 4", r4, "dist")

# ================================================================== Result 2: Table 7 IV
BASE = ["any", "amount", "amount2", "dist", "dist2"]
Z = BASE + [f"{z}_{g}" for g in ["male", "male_hiv", "hiv"] for z in BASE]
DO_BASE = ["any", "amount", "under"]                     # .do lines 229-237
Z_DO = DO_BASE + [f"{z}_{g}" for g in ["male", "male_hiv", "hiv"] for z in DO_BASE]
C7 = ["hiv2004", "male", "age", "age2", "simaverage", "rumphi"]
C7_FE = ["hiv2004", "male", "age", "age2"]  # simaverage is constant within zone
ENDOG = ["got", "got_hiv"]
variants7 = {
    "A. Published spec": dict(x=C7, z=Z),
    "B. Zone fixed effects": dict(x=C7_FE, z=Z, fe="zone"),
    "C. Cluster by zone": dict(x=C7, z=Z, cluster="zone"),
    "D. No covariates": dict(x=["hiv2004", "rumphi"], z=Z),
    "E. .do-file spec (12 instruments)": dict(x=C7, z=Z_DO),
}
for v, spec in variants7.items():
    for y in ["anycond", "numcond"]:
        res = regress(iv, y, spec["x"], endog=ENDOG, instruments=spec["z"],
                      cluster=spec.get("cluster", "villnum"), fe=spec.get("fe"))
        record("T7", v, y, res, "got")                     # effect for HIV-negatives
        record("T7", v, y, res, "got_hiv")                 # HIV+ minus HIV- difference
        est = res.params["got"] + res.params["got_hiv"]    # effect for HIV-positives
        V = res.cov.loc[ENDOG, ENDOG].values
        record("T7", v, y, res, "HIV+ effect (got + got_hiv)", est,
               float(np.sqrt(V.sum())))

out = pd.DataFrame(rows)
out.round(4).to_csv(TABLES / "robustness.csv", index=False)
pd.set_option("display.width", 200)
show = out.assign(est=out.coef.map("{:.3f}".format) + " (" + out.se.map("{:.3f}".format) + ")")
print(show[["result", "variant", "model", "term", "est", "p", "n", "clusters"]]
      .round(3).to_string(index=False))

# ================================================================== figure
# Two panels: (A) incentive effect on learning results (Table 4 col 3 'any');
#             (B) IV effect of learning HIV+ status on number of condoms.
set_plot_style()
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
# (the .do variant is left out of panel A: without amount^2 its "any" coefficient
#  measures a different thing, so it is not comparable)
pa = out[(out.result == "T4") & (out.term == "any") & ~out.variant.str.startswith("E.")]
pb = out[(out.result == "T7") & (out.model == "numcond") & (out.term.str.startswith("HIV+"))]
for ax, p, title, xlabel in [
        (axes[0], pa, "A. Any incentive -> learned result (Table 4, col 3)", "Effect (share)"),
        (axes[1], pb, "B. Learned HIV+ status -> condoms bought (Table 7, col 4)", "Effect (number of condoms)")]:
    y = np.arange(len(p))[::-1]
    colors = [BLUE if v.startswith("A.") else GRAY for v in p.variant]
    ax.errorbar(p.coef, y, xerr=1.96 * p.se, fmt="none", ecolor=colors, elinewidth=2)
    ax.scatter(p.coef, y, color=colors, s=30, zorder=3)
    ax.axvline(0, color=ORANGE, lw=1, ls="--")
    ax.set_yticks(y, p.variant, fontsize=8)
    ax.set_title(title, loc="left", fontsize=9.5)
    ax.set_xlabel(xlabel)
    ax.grid(axis="y", visible=False)
fig.tight_layout()
save_fig(fig, "fig_robustness")
print("\nSaved output/tables/robustness.csv and output/figures/fig_robustness.pdf")
