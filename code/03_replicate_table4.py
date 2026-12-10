"""
03_replicate_table4.py — Table 4 (effect of incentives and distance on learning HIV results),
Figure 3 (attendance by incentive) and Figure 4 (attendance by distance).

What: regresses got (= learned HIV result) on the randomized incentive and distance with
      controls, exactly as in the published Table 4:
        (1) any incentive                     (2) + amount ($)
        (3) + amount^2                        (4) + distance, distance^2, simulated avg. distance
        (5) + over 1.5 km, simulated avg. distance
      Controls in all columns: male, HIV, age, age^2, district dummies. SEs clustered by village.
      Columns 6-10: same as 1-5 with a probit (marginal effects at the mean, like Stata dprobit).
Why:  this is the paper's first main result (the "demand" for learning HIV status). Because
      the incentive and the results-center location were randomized, these regressions
      estimate causal (intention-to-treat) effects of Z on D.
Input:  data/clean/analysis_main.csv
Output: output/tables/table4.csv, repcheck_03.csv, output/figures/fig3_*.pdf, fig4_*.pdf
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pyfixest as pf
import statsmodels.api as sm

from utils import (BLUE, GRAY, INK, ORANGE, TABLES, RepCheck, coef_table, load_clean, mean_ci,
                   regress, save_fig, set_plot_style)

rc = RepCheck("03")
df = load_clean("main")
CONTROLS = ["male", "hiv2004", "age", "age2", "rumphi", "balaka"]
SPECS = {
    "(1)": ["any"],
    "(2)": ["any", "amount"],
    "(3)": ["any", "amount", "amount2"],
    "(4)": ["any", "amount", "amount2", "dist", "dist2", "simaverage"],
    "(5)": ["any", "amount", "amount2", "over", "simaverage"],
}

# ------------------------------------------------------------------ OLS, columns 1-5
ols = {col: regress(df, "got", x + CONTROLS) for col, x in SPECS.items()}

# Paper's published numbers: {term: (coef, se)}
PAPER_OLS = {
    "(1)": {"any": (0.431, 0.023), "hiv2004": (-0.055, 0.031), "male": (-0.010, 0.019),
            "rumphi": (-0.137, 0.029), "balaka": (-0.118, 0.023), "const": (0.346, 0.059)},
    "(2)": {"any": (0.309, 0.026), "amount": (0.091, 0.012), "hiv2004": (-0.052, 0.032),
            "rumphi": (-0.155, 0.029), "balaka": (-0.123, 0.024), "const": (0.365, 0.058)},
    "(3)": {"any": (0.218, 0.029), "amount": (0.274, 0.036), "amount2": (-0.063, 0.011),
            "hiv2004": (-0.050, 0.032), "rumphi": (-0.161, 0.029), "balaka": (-0.122, 0.024),
            "const": (0.370, 0.058)},
    "(4)": {"any": (0.220, 0.029), "amount": (0.274, 0.035), "amount2": (-0.063, 0.011),
            "dist": (-0.076, 0.027), "dist2": (0.010, 0.005), "simaverage": (0.005, 0.014),
            "hiv2004": (-0.058, 0.031), "rumphi": (-0.151, 0.028), "balaka": (-0.114, 0.026),
            "const": (0.442, 0.067)},
    "(5)": {"any": (0.219, 0.029), "amount": (0.273, 0.036), "amount2": (-0.063, 0.011),
            "over": (-0.037, 0.023), "simaverage": (-0.007, 0.012), "hiv2004": (-0.055, 0.031),
            "rumphi": (-0.156, 0.029), "balaka": (-0.109, 0.027), "const": (0.395, 0.060)},
}
for col, res in ols.items():
    rc.add_model("4", col, res, PAPER_OLS[col])
    rc.add("4", col, "R2", [0.18, 0.20, 0.21, 0.21, 0.21][int(col[1]) - 1], res.rsquared, "r2", tol=0.006)

# Cross-check: pyfixest (the package the course setup suggested) gives identical results.
pf_res = pf.feols("got ~ any + male + hiv2004 + age + age2 + rumphi + balaka", data=df,
                  vcov={"CRV1": "villnum"})
assert np.isclose(pf_res.coef()["any"], ols["(1)"].params["any"])
assert np.isclose(pf_res.se()["any"], ols["(1)"].std_errors["any"])

# ------------------------------------------------------------------ probit, columns 6-10
# Stata's dprobit reports marginal effects at the covariate means; for 0/1 variables it uses
# the discrete change from 0 to 1. statsmodels: get_margeff(at="mean", dummy=True).
PAPER_PROBIT = {
    "(6)": {"any": (0.438, 0.022), "hiv2004": (-0.062, 0.036)},
    "(7)": {"any": (0.279, 0.030), "amount": (0.115, 0.016), "hiv2004": (-0.063, 0.038)},
    "(8)": {"any": (0.175, 0.033), "amount": (0.311, 0.042), "amount2": (-0.070, 0.014),
            "hiv2004": (-0.060, 0.037)},
    "(9)": {"any": (0.181, 0.033), "amount": (0.309, 0.042), "amount2": (-0.069, 0.014),
            "dist": (-0.094, 0.034), "dist2": (0.013, 0.006), "hiv2004": (-0.069, 0.037)},
    "(10)": {"any": (0.178, 0.033), "amount": (0.309, 0.043), "amount2": (-0.069, 0.014),
             "over": (-0.044, 0.026), "hiv2004": (-0.066, 0.037)},
}
probit_rows = {}
for (col, x), pcol in zip(SPECS.items(), PAPER_PROBIT):
    X = sm.add_constant(df[x + CONTROLS])
    fit = sm.Probit(df["got"], X).fit(disp=0, cov_type="cluster",
                                      cov_kwds={"groups": df["villnum"]})
    me = fit.get_margeff(at="mean", dummy=True).summary_frame()
    probit_rows[pcol] = me
    for term, (pc, pse) in PAPER_PROBIT[pcol].items():
        rc.add("4", pcol, term, pc, me.loc[term, "dy/dx"], "coef", note="probit ME at mean")
        rc.add("4", pcol, term, pse, me.loc[term, "Std. Err."], "se", note="probit ME at mean")

# ------------------------------------------------------------------ save Table 4
LABELS = {"any": "Any incentive", "amount": "Amount of incentive ($)", "amount2": "Amount^2",
          "dist": "Distance (km)", "dist2": "Distance^2", "over": "Over 1.5 km",
          "simaverage": "Simulated avg. distance", "hiv2004": "HIV positive", "male": "Male",
          "age": "Age", "rumphi": "Rumphi", "balaka": "Balaka", "const": "Constant"}
t4 = coef_table(ols, list(LABELS), LABELS,
                extra_rows={"Mean of got": {c: f"{df.got.mean():.2f}" for c in ols}})
for pcol, me in probit_rows.items():  # append probit marginal effects as extra columns
    t4[pcol] = ""
    for term, lab in LABELS.items():
        if term in me.index:
            t4.loc[lab, pcol] = f"{me.loc[term, 'dy/dx']:.3f}"
            t4.iloc[t4.index.get_loc(lab) + 1, t4.columns.get_loc(pcol)] = f"({me.loc[term, 'Std. Err.']:.3f})"
t4.to_csv(TABLES / "table4.csv")
print("Table 4 (OLS cols 1-5, probit marginal effects cols 6-10):")
print(t4.to_string())

# ------------------------------------------------------------------ Figure 3
# Panel A: share learning results by any incentive; panel B: by incentive amount bins
# (bins from .do lines 372-378). Bars show means with 95% CIs (normal approximation).
set_plot_style()
bins = [-0.001, 0.0001, 0.2, 0.5, 1.0, 1.5, 2.0, 2.8, 10]
labels = ["0", "0.01-\n0.19", "0.20-\n0.49", "0.50-\n0.99", "1.00-\n1.49", "1.50-\n1.99", "2.00-\n2.79", "2.80+"]
df["amount_bin"] = pd.cut(df["amount"], bins=bins, labels=labels, right=False)
fig, axes = plt.subplots(1, 2, figsize=(9, 3.4), gridspec_kw={"width_ratios": [1, 2.4]})
stats_any = [mean_ci(df.loc[df["any"] == v, "got"]) for v in (0, 1)]
axes[0].bar(["No incentive", "Any incentive"], [s[0] for s in stats_any],
            yerr=[s[1] for s in stats_any], color=[GRAY, BLUE], width=0.55, capsize=3, ecolor=INK)
axes[0].set_ylabel("Share who learned HIV result")
axes[0].set_title("A. Any incentive", loc="left", fontsize=10)
stats_bin = [mean_ci(df.loc[df.amount_bin == b, "got"]) for b in labels]
axes[1].bar(labels, [s[0] for s in stats_bin], yerr=[s[1] for s in stats_bin],
            color=[GRAY] + [BLUE] * (len(labels) - 1), width=0.65, capsize=3, ecolor=INK)
axes[1].set_xlabel("Incentive amount (US$)")
axes[1].set_title("B. Incentive amount", loc="left", fontsize=10)
axes[1].tick_params(axis="x", labelsize=8)
for ax in axes:
    ax.set_ylim(0, 1)
    ax.grid(axis="x", visible=False)
save_fig(fig, "fig3_attendance_by_incentive")
print("\nFigure 3 shares:", {k: round(s[0], 3) for k, s in zip(["none", "any"], stats_any)})

# ------------------------------------------------------------------ Figure 4
# The paper uses a Fan locally-weighted regression with bootstrap bands (Figure-4-*.do).
# We show a simpler version: binned means (0.5 km bins) with 95% CIs, separately for
# people with and without an incentive (combines the paper's panels A and B).
dbins = np.arange(0, 5.5, 0.5)
df["dist_bin"] = pd.cut(df["dist"], dbins)
fig, ax = plt.subplots(figsize=(6, 3.6))
for v, color, name in [(1, BLUE, "Any incentive"), (0, ORANGE, "No incentive")]:
    g = df[df["any"] == v].groupby("dist_bin", observed=True)["got"]
    m, n = g.mean(), g.size()
    keep = n >= 20  # hide bins with very few people
    se = np.sqrt(m * (1 - m) / n)
    x = np.array([b.mid for b in m.index])[keep]
    ax.errorbar(x, m[keep], yerr=1.96 * se[keep], color=color, marker="o", markersize=4,
                capsize=2, label=name)
ax.set_xlabel("Distance to assigned results center (km)")
ax.set_ylabel("Share who learned HIV result")
ax.set_ylim(0, 1)
ax.legend(loc="lower left")
save_fig(fig, "fig4_attendance_by_distance")

out = rc.save()
print(out[out.status != "match"][["table", "column", "item", "kind", "paper", "ours", "status"]].to_string(index=False))
