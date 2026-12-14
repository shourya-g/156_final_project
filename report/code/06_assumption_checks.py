"""
06_assumption_checks.py — appraise the identifying assumptions (Step 4).

What:
  1. Balance (Table 3): regress each baseline covariate on the randomized variables (any,
     amount, amount^2, distance, distance^2, district dummies) + a joint F-test that the
     five randomized terms are all zero (the paper reports coefficients only).
  2. Balance AFTER attrition: the same test inside the IV sample (n = 1,008). Randomization
     guarantees balance in the full sample, not in the subset that is re-interviewed.
  3. Attrition (Table 1C): does the randomized incentive/distance predict who is
     re-interviewed? Also separately for HIV-positives.
  4. Was the voucher lottery followed? Compare the actual voucher distribution with the
     planned ("theoretical") one, by district: share of zeros, mean, KS test (Figure 2).
  5. Missing `hadsex12` (defines the IV sample): is missingness related to the randomized
     variables?
Why:  rubric "appraise assumptions". In Ding's notation (Ch 21) the IV analysis needs
      (i) randomization of Z, (ii) monotonicity, (iii) exclusion restriction, and the
      ITT analysis needs (i). Checks 1, 2, 4 probe (i); check 3 and 5 probe whether the
      analyzed sample is still "as good as randomized". First-stage strength is in
      04_replicate_iv.py (Table 6 F-statistics).
Input:  data/clean/analysis_main.csv, raw Theoretical-Dist.-of-Incentives.dta
Output: output/tables/table3_balance.csv, balance_iv_sample.csv, table1c_attrition.csv,
        voucher_distribution.csv, repcheck_06.csv, output/figures/fig2_voucher_distribution.pdf
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from utils import (BLUE, DISTRICTS, ORANGE, RAW_THEORY, TABLES, RepCheck, joint_F,
                   load_clean, regress, save_fig, set_plot_style)

rc = RepCheck("06")
main = load_clean("main")
iv = load_clean("iv")
Z5 = ["any", "amount", "amount2", "dist", "dist2"]
pd.set_option("display.width", 200)

# ================================================================== 1. Table 3 balance
COVARS = {"male": "Male", "age": "Age", "hiv2004": "HIV positive", "educ2004": "Years of education",
          "land2004": "Owns land", "hadsex12": "Had sex in 2004", "usecondom04": "Used condom in 2004"}
PAPER_T3 = {  # covariate: {term: (coef, se)}, N
    "male": ({"any": (-0.051, 0.039), "amount": (0.06, 0.055), "amount2": (-0.015, 0.018),
              "dist": (-0.025, 0.022), "dist2": (0.006, 0.004), "const": (0.487, 0.030)}, 2812),
    "age": ({"any": (2.034, 0.993), "amount": (-0.185, 1.331), "amount2": (-0.103, 0.435),
             "dist": (-0.211, 1.133), "dist2": (0.096, 0.240), "const": (30.585, 1.217)}, 2812),
    "hiv2004": ({"any": (0.001, 0.020), "amount": (-0.018, 0.024), "amount2": (0.005, 0.008),
                 "dist": (0.026, 0.016), "dist2": (0.004, 0.003), "const": (0.101, 0.023)}, 2812),
    "educ2004": ({"any": (-0.25, 0.284), "amount": (0.022, 0.356), "amount2": (0.038, 0.116),
                  "dist": (-0.089, 0.330), "dist2": (-0.015, 0.064), "const": (3.311, 0.366)}, 2530),
    "land2004": ({"any": (0.018, 0.033), "amount": (0.005, 0.043), "amount2": (0.002, 0.014),
                  "dist": (-0.045, 0.033), "dist2": (0.011, 0.007), "const": (0.768, 0.036)}, 2594),
    "hadsex12": ({"any": (-0.027, 0.033), "amount": (-0.029, 0.048), "amount2": (0.008, 0.015),
                  "dist": (0.012, 0.028), "dist2": (-0.001, 0.005), "const": (0.791, 0.037)}, 2343),
    "usecondom04": ({"any": (0.006, 0.029), "amount": (-0.061, 0.045), "amount2": (0.022, 0.016),
                     "dist": (0.041, 0.028), "dist2": (-0.006, 0.005), "const": (0.167, 0.036)}, 2374),
}


def balance_table(data, district_dummies):
    rows = []
    for v, label in COVARS.items():
        r = regress(data, v, Z5 + district_dummies)
        F, p = joint_F(r, Z5)
        row = {"covariate": label, "N": int(r.nobs)}
        for t in Z5 + ["const"]:
            row[t] = f"{r.params[t]:.3f} ({r.std_errors[t]:.3f})"
        row["joint F (5 terms)"], row["joint p"] = round(F, 2), round(p, 3)
        rows.append((v, r, row))
    return rows


t3 = balance_table(main, ["rumphi", "balaka"])
for v, r, _ in t3:
    terms, n = PAPER_T3[v]
    # Two published coefficients have the same magnitude as ours but the opposite sign
    # (HIV ~ distance, education ~ amount): most likely lost minus signs in the manuscript.
    note = {"hiv2004": "dist: same size, opposite sign (likely sign typo in paper)",
            "educ2004": "amount: same size, opposite sign (likely sign typo in paper)"}.get(v, "")
    rc.add_model("3", COVARS[v], r, terms, note=note)
    rc.add("3", COVARS[v], "N", n, r.nobs, "n", tol=0)
t3_df = pd.DataFrame([row for *_, row in t3])
t3_df.to_csv(TABLES / "table3_balance.csv", index=False)
print("1. Balance in the main sample (Table 3) + joint test of the randomized terms:")
print(t3_df[["covariate", "N", "any", "amount", "dist", "joint F (5 terms)", "joint p"]].to_string(index=False))

# ================================================================== 2. balance after attrition
# IV sample is only Balaka + Rumphi -> one district dummy. hadsex12 is constant (=1) there.
rows = []
for v, label in COVARS.items():
    if v == "hadsex12":
        continue  # everyone in the IV sample had sex in 2004 by definition
    r = regress(iv, v, Z5 + ["rumphi"])
    F, p = joint_F(r, Z5)
    rows.append({"covariate": label, "N": int(r.nobs),
                 "any": f"{r.params['any']:.3f} ({r.std_errors['any']:.3f})",
                 "amount": f"{r.params['amount']:.3f} ({r.std_errors['amount']:.3f})",
                 "dist": f"{r.params['dist']:.3f} ({r.std_errors['dist']:.3f})",
                 "joint F (5 terms)": round(F, 2), "joint p": round(p, 3)})
bal_iv = pd.DataFrame(rows)
bal_iv.to_csv(TABLES / "balance_iv_sample.csv", index=False)
print("\n2. Balance inside the IV sample (re-interviewed & sexually active, n = 1,008):")
print(bal_iv.to_string(index=False))

# ================================================================== 3. attrition (Table 1C)
elig = main[main.eligible_followup == 1]
X1C = ["got", "any", "amount", "amount2", "dist", "dist2", "hiv2004",
       "male", "age", "age2", "simaverage", "rumphi"]
r1c = regress(elig, "followupsurvey", X1C)
rc.add_model("1C", "", r1c, {"got": (0.240, 0.022), "any": (0.068, 0.044),
                             "amount": (-0.098, 0.056), "amount2": (0.025, 0.017),
                             "dist": (0.013, 0.047), "dist2": (-0.007, 0.008),
                             "hiv2004": (-0.171, 0.044)})
rc.add("1C", "", "N", 2021, r1c.nobs, "n", tol=0)
rc.add("1C", "", "R2", 0.09, r1c.rsquared, "r2", tol=0.006)
F1c, p1c = joint_F(r1c, Z5)

# Table 1C controls for `got`, which is itself affected by Z (a "bad control"). A cleaner
# test of differential attrition regresses follow-up on Z only (+ design controls):
r_att = regress(elig, "followupsurvey", Z5 + ["simaverage", "rumphi"])
F_att, p_att = joint_F(r_att, Z5)
r_att_pos = regress(elig[elig.hiv2004 == 1], "followupsurvey", Z5 + ["simaverage", "rumphi"])
F_pos, p_pos = joint_F(r_att_pos, Z5)
att = pd.DataFrame({
    "Table 1C (paper spec)": r1c.params.round(3).astype(str) + " (" + r1c.std_errors.round(3).astype(str) + ")",
    "Z only (all)": r_att.params.round(3).astype(str) + " (" + r_att.std_errors.round(3).astype(str) + ")",
    "Z only (HIV+)": r_att_pos.params.round(3).astype(str) + " (" + r_att_pos.std_errors.round(3).astype(str) + ")",
})
att.loc["joint F / p (5 Z terms)"] = [f"{F1c:.2f} / {p1c:.3f}", f"{F_att:.2f} / {p_att:.3f}",
                                      f"{F_pos:.2f} / {p_pos:.3f}"]
att.loc["N"] = [str(int(r1c.nobs)), str(int(r_att.nobs)), str(int(r_att_pos.nobs))]
att.to_csv(TABLES / "table1c_attrition.csv")
print("\n3. Attrition at follow-up (Balaka + Rumphi, n = 2,021):")
print(att.to_string())
print(f"   Follow-up rate: HIV- {elig.loc[elig.hiv2004 == 0, 'in_followup'].mean():.2f}, "
      f"HIV+ {elig.loc[elig.hiv2004 == 1, 'in_followup'].mean():.2f}")

# ================================================================== 4. voucher lottery vs plan
theory = pd.read_stata(RAW_THEORY)  # planned draws (US$), 1,000 per district
vd_rows = []
for site, name in DISTRICTS.items():
    act = main.loc[main.site == site, "amount"]
    plan = theory.loc[theory.site == site, "tinc"]
    ks = stats.ks_2samp(act, plan)
    vd_rows.append({"district": name, "n": len(act),
                    "planned share zero": (plan == 0).mean(), "actual share zero": (act == 0).mean(),
                    "planned mean $": plan.mean(), "actual mean $": act.mean(),
                    "KS stat": ks.statistic, "KS p": ks.pvalue})
ks_all = stats.ks_2samp(main["amount"], theory["tinc"])
vd_rows.append({"district": "All (pooled)", "n": len(main),
                "planned share zero": (theory.tinc == 0).mean(), "actual share zero": (main.amount == 0).mean(),
                "planned mean $": theory.tinc.mean(), "actual mean $": main.amount.mean(),
                "KS stat": ks_all.statistic, "KS p": ks_all.pvalue})
vd = pd.DataFrame(vd_rows)
vd.round(3).to_csv(TABLES / "voucher_distribution.csv", index=False)
print("\n4. Voucher lottery: planned vs actual distribution")
print(vd.round(3).to_string(index=False))
# Paper fn. 5: "actual incentives ... $0.22 higher than the theoretical distribution"
# (.do line 362: reg tinc theory, on actual + theoretical rows stacked)
rc.add("Fig2/fn5", "", "actual - planned mean ($)", 0.22,
       main["amount"].mean() - theory["tinc"].mean(), "stat", tol=0.006)

set_plot_style()
fig, axes = plt.subplots(1, 3, figsize=(10, 3.2), sharey=True)
for ax, (site, name) in zip(axes, DISTRICTS.items()):
    for vals, color, lab in [(theory.loc[theory.site == site, "tinc"], ORANGE, "Planned"),
                             (main.loc[main.site == site, "amount"], BLUE, "Actual")]:
        x = np.sort(vals.values)
        ax.step(x, np.arange(1, len(x) + 1) / len(x), where="post", color=color, label=lab)
    ax.set_title(name, loc="left", fontsize=10)
    ax.set_xlabel("Voucher amount (US$)")
axes[0].set_ylabel("Cumulative share")
axes[0].legend(loc="lower right")
save_fig(fig, "fig2_voucher_distribution")

# ================================================================== 5. who is missing hadsex12?
fol = load_clean("followup").assign(missing_hadsex=lambda d: d.hadsex12.isna().astype(int))
r_miss = regress(fol, "missing_hadsex", Z5 + ["simaverage", "rumphi"])
F_miss, p_miss = joint_F(r_miss, Z5)
print(f"\n5. hadsex12 missing for {fol.missing_hadsex.mean():.1%} of the follow-up sample; "
      f"joint test that Z predicts missingness: F = {F_miss:.2f}, p = {p_miss:.3f}")

out = rc.save()
print(out[out.status != "match"][["table", "column", "item", "kind", "paper", "ours", "status", "note"]].to_string(index=False))
