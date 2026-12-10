"""
04_replicate_iv.py — Table 6 (first stage), Table 7 (OLS and IV effects of learning HIV
status on condom purchases and sex) and Figure 5.

What: IV sample = people re-interviewed at follow-up who reported sex in 2004 (n = 1,008).
      Two "treatments received" (endogenous): got (learned result) and got x HIV.
      Instruments (20): any, amount, amount^2, distance, distance^2, each alone and
      interacted with male, HIV, and male x HIV (as in the published table notes).
      Controls: HIV, male, age, age^2, simulated average distance, Rumphi dummy.
      Table 6 = the two first-stage OLS regressions + joint F-test of the 20 instruments.
      Table 7 = OLS and 2SLS for 4 outcomes. SEs clustered by village (57 villages).
Why:  the paper's second main result. Learning one's status is chosen, so OLS may be biased;
      the randomized incentive/distance shift who learns their status for reasons unrelated
      to the person, so 2SLS estimates a local average treatment effect (Ding Ch 21, 23).
How to read Table 7: "Got results" = effect for HIV-negatives; "Got x HIV" = how much larger
      the effect is for HIV-positives; the effect for HIV-positives = sum of the two
      (we report it and its p-value, as in the paper's bottom row).
Input:  data/clean/analysis_main.csv
Output: output/tables/table6.csv, table7.csv, repcheck_04.csv, output/figures/fig5_*.pdf
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from utils import (BLUE, GRAY, INK, TABLES, RepCheck, coef_table, joint_F, load_clean, mean_ci,
                   regress, save_fig, set_plot_style)

rc = RepCheck("04")
d = load_clean("iv")
print(f"IV sample: n = {len(d):,}, villages = {d.villnum.nunique()}, HIV+ = {int(d.hiv2004.sum())}")

BASE = ["any", "amount", "amount2", "dist", "dist2"]
Z = (BASE + [f"{z}_male" for z in BASE] + [f"{z}_male_hiv" for z in BASE]
     + [f"{z}_hiv" for z in BASE])
CONTROLS = ["hiv2004", "male", "age", "age2", "simaverage", "rumphi"]
ENDOG = ["got", "got_hiv"]

# ------------------------------------------------------------------ Table 6: first stage
fs = {"(1) got": regress(d, "got", Z + CONTROLS),
      "(2) got x HIV": regress(d, "got_hiv", Z + CONTROLS)}
F = {k: joint_F(r, Z) for k, r in fs.items()}

PAPER_T6 = {  # term: (col1 coef, col1 se, col2 coef, col2 se)
    "any": (0.153, 0.081, -0.001, 0.004), "amount": (0.309, 0.089, 0.001, 0.002),
    "amount2": (-0.067, 0.026, 0.000, 0.001), "dist": (-0.117, 0.062, 0.003, 0.005),
    "dist2": (0.018, 0.011, 0.000, 0.001), "any_male": (0.047, 0.104, -0.001, 0.006),
    "amount_male": (-0.058, 0.130, -0.001, 0.002), "amount2_male": (0.023, 0.040, 0.000, 0.001),
    "dist_male": (0.199, 0.076, -0.003, 0.011), "dist2_male": (-0.033, 0.013, 0.001, 0.002),
    "any_male_hiv": (-0.161, 0.442, -0.185, 0.392), "amount_male_hiv": (-0.714, 0.638, -0.778, 0.592),
    "amount2_male_hiv": (0.195, 0.177, 0.23, 0.172), "dist_male_hiv": (0.401, 0.193, 0.385, 0.184),
    "dist2_male_hiv": (-0.059, 0.036, -0.054, 0.036), "any_hiv": (-0.067, 0.235, 0.165, 0.213),
    "amount_hiv": (0.750, 0.377, 1.035, 0.350), "amount2_hiv": (-0.235, 0.115, -0.301, 0.109),
    "dist_hiv": (-0.171, 0.237, -0.221, 0.224), "dist2_hiv": (0.034, 0.046, 0.04, 0.045),
    "hiv2004": (-0.231, 0.275, 0.236, 0.259), "male": (-0.279, 0.112, 0.004, 0.018),
    "const": (0.406, 0.103, 0.026, 0.015),
}
rc.add_model("6", "(1)", fs["(1) got"], {t: v[:2] for t, v in PAPER_T6.items()})
rc.add_model("6", "(2)", fs["(2) got x HIV"], {t: v[2:] for t, v in PAPER_T6.items()})
rc.add("6", "(1)", "F (20 instruments)", 74.98, F["(1) got"][0], "F", tol=0.006)
rc.add("6", "(2)", "F (20 instruments)", 193.29, F["(2) got x HIV"][0], "F", tol=0.006)

t6 = coef_table(fs, list(PAPER_T6), extra_rows={
    "F-stat (20 excluded instruments)": {k: f"{v[0]:.2f}" for k, v in F.items()}})
t6.to_csv(TABLES / "table6.csv")
print(f"\nTable 6 first-stage F (clustered, 20 instruments): "
      f"got = {F['(1) got'][0]:.2f}, got x HIV = {F['(2) got x HIV'][0]:.2f} (paper 74.98, 193.29)")

# ------------------------------------------------------------------ Table 7: OLS and IV
OUTCOMES = {"anycond": "Bought condoms", "numcond": "Number of condoms bought",
            "bought": "Reported buying condoms", "havesex_fo": "Reported sex at follow-up"}
PAPER_T7 = {  # (col, outcome, method): {term: (coef, se)}, then p-value of got + got_hiv = 0
    ("(1)", "anycond", "OLS"): ({"got": (-0.022, 0.025), "got_hiv": (0.418, 0.143), "hiv2004": (-0.175, 0.085)}, 0.01),
    ("(2)", "anycond", "IV"): ({"got": (-0.069, 0.062), "got_hiv": (0.248, 0.169), "hiv2004": (-0.073, 0.123)}, 0.30),
    ("(3)", "numcond", "OLS"): ({"got": (-0.193, 0.148), "got_hiv": (1.778, 0.564), "hiv2004": (-0.873, 0.275)}, 0.01),
    ("(4)", "numcond", "IV"): ({"got": (-0.303, 0.285), "got_hiv": (1.689, 0.784), "hiv2004": (-0.831, 0.375)}, 0.07),
    ("(5)", "bought", "OLS"): ({"got": (-0.006, 0.018), "got_hiv": (0.098, 0.084), "hiv2004": (-0.029, 0.055)}, 0.26),
    ("(6)", "bought", "IV"): ({"got": (0.017, 0.050), "got_hiv": (-0.027, 0.092), "hiv2004": (0.053, 0.074)}, 0.90),
    ("(7)", "havesex_fo", "OLS"): ({"got": (0.016, 0.032), "got_hiv": (-0.072, 0.121), "hiv2004": (-0.043, 0.112)}, 0.64),
    ("(8)", "havesex_fo", "IV"): ({"got": (-0.004, 0.060), "got_hiv": (-0.079, 0.229), "hiv2004": (-0.041, 0.156)}, 0.69),
}


def hiv_pos_effect(res):
    """Effect for HIV-positives = b_got + b_got_hiv, its clustered SE and p-value (t, G-1 df)."""
    est = res.params["got"] + res.params["got_hiv"]
    V = res.cov.loc[ENDOG, ENDOG].values
    se = float(np.sqrt(np.ones(2) @ V @ np.ones(2)))
    p = 2 * stats.t.sf(abs(est / se), res.n_clusters - 1)
    return est, se, p


t7_models, extra = {}, {"Mean of outcome": {}, "Effect for HIV+ (got + got x HIV)": {},
                        "  (SE)": {}, "p-value: effect for HIV+ = 0": {}}
for (col, y, method), (paper_terms, paper_p) in PAPER_T7.items():
    if method == "OLS":
        res = regress(d, y, ENDOG + CONTROLS)
    else:
        res = regress(d, y, CONTROLS, endog=ENDOG, instruments=Z)
    name = f"{col} {method}: {y}"
    t7_models[name] = res
    rc.add_model("7", col, res, paper_terms)
    est, se, p = hiv_pos_effect(res)
    rc.add("7", col, "p(got + got_hiv = 0)", paper_p, p, "p", tol=0.006)
    extra["Mean of outcome"][name] = f"{d[y].mean():.2f}"
    extra["Effect for HIV+ (got + got x HIV)"][name] = f"{est:.3f}"
    extra["  (SE)"][name] = f"({se:.3f})"
    extra["p-value: effect for HIV+ = 0"][name] = f"{p:.2f}"

LABELS = {"got": "Got results", "got_hiv": "Got results x HIV", "hiv2004": "HIV",
          "male": "Male", "age": "Age", "simaverage": "Simulated avg. distance",
          "rumphi": "Rumphi", "const": "Constant"}
t7 = coef_table(t7_models, list(LABELS), LABELS, extra_rows=extra)
t7.to_csv(TABLES / "table7.csv")
print("\nTable 7 (main rows):")
print(t7.iloc[:6].to_string())
print(t7.iloc[-4:].to_string())

# ------------------------------------------------------------------ Figure 5
# Share buying condoms by whether the person learned their result, separately by HIV status.
# The .do file (lines 389-390) uses the whole follow-up sample; the figure note in the paper
# says "who reported having sex during 2004". We draw both and label which is which.
set_plot_style()
fol = load_clean("followup")
fig, axes = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)
for ax, (data, title) in zip(axes, [(fol, "A. All follow-up respondents (n = 1,524)"),
                                    (d, "B. Sexually active at baseline (n = 1,008)")]):
    xs, ms, es, cs = [], [], [], []
    for hiv, hname in [(0, "HIV-"), (1, "HIV+")]:
        for got, gname in [(0, "not learned"), (1, "learned")]:
            m, e, n = mean_ci(data.loc[(data.hiv2004 == hiv) & (data.got == got), "anycond"])
            xs.append(f"{hname}\n{gname}\n(n={n})")
            ms.append(m), es.append(e), cs.append(BLUE if got else GRAY)
    ax.bar(range(4), ms, yerr=es, color=cs, width=0.6, capsize=3, ecolor=INK)
    ax.set_xticks(range(4), xs, fontsize=8)
    ax.set_title(title, loc="left", fontsize=9.5)
    ax.grid(axis="x", visible=False)
axes[0].set_ylabel("Share buying condoms at follow-up")
save_fig(fig, "fig5_condoms_by_learning_and_hiv")

out = rc.save()
print(out[out.status != "match"][["table", "column", "item", "kind", "paper", "ours", "status"]].to_string(index=False))
