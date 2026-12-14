"""
09_sensitivity.py — re-analysis, part 3: how fragile are the IV conclusions to violations
of two assumptions? (PLAN 5.2 exclusion restriction, 5.3 attrition)

What:
  5.2 Exclusion restriction. The voucher is cash, paid when people collect their result.
      If the voucher affected condom purchases directly (not only through learning one's
      status), the LATE is biased. Suppose the voucher changes Y by delta for people whose
      D it does not change (always- and never-takers). Then
          ITT_Y = pi_c * LATE + (1 - pi_c) * delta   =>   LATE(delta) = (ITT_Y - (1 - pi_c) delta) / pi_c.
      We plot LATE(delta) and report the "break-even" delta that would make the LATE zero.
  5.3 Attrition. Y is only observed for people re-interviewed at follow-up, and the voucher
      raises the chance of being re-interviewed (06_assumption_checks). We (a) estimate that
      effect design-based (stratified Neyman + FRT within district) and (b) compute Lee (2009)
      bounds on the ITT of the voucher on condom purchases, for the "always-responders" (people
      who would be re-interviewed with or without a voucher).
Why:  the rubric asks us to appraise assumptions. Neither assumption can be tested directly,
      so we show how much they would have to fail to change the conclusion.
      Note on 5.2: the design already limits the cash channel (condoms could only be bought
      with the ~30 cents given at the interview), and the voucher's cash goes only to people
      who learned their result, so for compliers the cash and the information arrive together.
      Note on 5.3: Lee bounds assume monotone response (a voucher never makes someone LESS
      likely to be re-interviewed). In Ding's terms this is principal stratification on the
      post-treatment variable "re-interviewed" (Ch 26, "truncation by death").
Textbook (Ding; PDF pages): LATE Theorem 21.1 p.310; principal stratification Ch 26 p.375+.
      Lee, D. S. (2009), Review of Economic Studies 76(3): 1071-1102.
Input:  data/clean/analysis_main.csv; helpers in design.py, utils.py
Output: output/tables/reanalysis_exclusion.csv, reanalysis_attrition.csv, reanalysis_lee.csv,
        output/figures/fig_exclusion_sensitivity.pdf/.png
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from design import frt, neyman_strat
from utils import BLUE, GRAY, ORANGE, TABLES, load_clean, save_fig, set_plot_style

SEED = 156
main = load_clean("main")
iv = load_clean("iv")
TABLES.mkdir(parents=True, exist_ok=True)
pd.set_option("display.width", 200)
YS = {"anycond": "Bought any condoms", "numcond": "Number of condoms"}
GROUPS = {"HIV-negative": iv[iv.hiv2004 == 0], "HIV-positive": iv[iv.hiv2004 == 1]}

# ================================================================== 5.2 exclusion
print("5.2  Sensitivity of the LATE to a direct effect delta of the voucher")
set_plot_style()
fig, axes = plt.subplots(1, 2, figsize=(8.5, 3.2))
rows = []
for ax, (y, ylab) in zip(axes, YS.items()):
    deltas = np.linspace(-0.1, 0.1, 81) if y == "anycond" else np.linspace(-0.4, 0.4, 81)
    for (name, g), col in zip(GROUPS.items(), [BLUE, ORANGE]):
        pc = neyman_strat(g.got, g["any"], g.district)[0]
        itt_y = neyman_strat(g[y], g["any"], g.district)[0]
        ax.plot(deltas, (itt_y - (1 - pc) * deltas) / pc, color=col, label=name)
        rows.append({"group": name, "outcome": ylab, "share_compliers": pc, "ITT_Y": itt_y,
                     "LATE_if_delta_0": itt_y / pc,
                     "break_even_delta": itt_y / (1 - pc)})
    ax.axhline(0, color=GRAY, lw=0.8)
    ax.axvline(0, color=GRAY, lw=0.8, ls=":")
    ax.set_title(ylab, fontsize=10)
    ax.set_xlabel("Direct effect of voucher on Y (delta)")
axes[0].set_ylabel("Implied LATE")
axes[0].legend()
save_fig(fig, "fig_exclusion_sensitivity")
exc = pd.DataFrame(rows)
exc.to_csv(TABLES / "reanalysis_exclusion.csv", index=False)
print(exc.round(3).to_string(index=False))
print("   break_even_delta = direct effect needed to turn the LATE into zero."
      " For HIV-negatives the LATE is already about 0; for HIV-positives the HIV+ LATE itself is"
      " not identified with this instrument (see 08), so read that row with care.")

# ================================================================== 5.3a does Z change who is re-interviewed?
print("\n5.3a Effect of any voucher on being re-interviewed (stratified Neyman + within-district FRT)")
elig = main[main.eligible_followup == 1]
rows = []
for name, g in {"All eligible (Balaka+Rumphi)": elig,
                "Eligible & sexually active at baseline": elig[elig.hadsex12 == 1],
                "  ... HIV-negative": elig[(elig.hadsex12 == 1) & (elig.hiv2004 == 0)],
                "  ... HIV-positive": elig[(elig.hadsex12 == 1) & (elig.hiv2004 == 1)]}.items():
    t, se, small = neyman_strat(g.followupsurvey, g["any"], g.district)
    p = frt(g.followupsurvey, g["any"], g.district, seed=SEED)
    rows.append({"group": name, "n": len(g), "reinterview_rate": g.followupsurvey.mean(),
                 "rate_no_voucher": g.loc[g["any"] == 0, "followupsurvey"].mean(),
                 "rate_voucher": g.loc[g["any"] == 1, "followupsurvey"].mean(),
                 "effect_stratified": t, "se": se, "p_frt": p["p_diff"], "small_cell": small})
att = pd.DataFrame(rows)
att.to_csv(TABLES / "reanalysis_attrition.csv", index=False)
print(att.round(3).to_string(index=False))


# ================================================================== 5.3b Lee bounds
def lee_bounds(g, y):
    """Lee bounds on the ITT of the voucher on y among always-responders, within district,
    then averaged with district weights. In each district: q1, q0 = response rates with and
    without a voucher; if q1 > q0 the voucher arm has extra responders, so drop the share
    p = (q1 - q0) / q1 of its responders from the top (lower bound) or bottom (upper bound)."""
    lo = hi = 0.0
    for _, h in g.groupby("district"):
        w = len(h) / len(g)
        q1 = h.loc[h["any"] == 1, "followupsurvey"].mean()
        q0 = h.loc[h["any"] == 0, "followupsurvey"].mean()
        y1 = np.sort(h.loc[(h["any"] == 1) & (h.followupsurvey == 1), y].to_numpy())
        y0 = np.sort(h.loc[(h["any"] == 0) & (h.followupsurvey == 1), y].to_numpy())
        if q1 >= q0:
            k = int(np.floor((q1 - q0) / q1 * len(y1)))
            lo += w * (y1[: len(y1) - k].mean() - y0.mean())
            hi += w * (y1[k:].mean() - y0.mean())
        else:  # voucher arm responds less: trim the no-voucher arm instead
            k = int(np.floor((q0 - q1) / q0 * len(y0)))
            lo += w * (y1.mean() - y0[k:].mean())
            hi += w * (y1.mean() - y0[: len(y0) - k].mean())
    return lo, hi


print("\n5.3b Lee bounds on the ITT of the voucher on condom purchases (always-responders)")
rows = []
for name, g in {"Sexually active, HIV-negative": elig[(elig.hadsex12 == 1) & (elig.hiv2004 == 0)],
                "Sexually active, HIV-positive": elig[(elig.hadsex12 == 1) & (elig.hiv2004 == 1)]}.items():
    resp = g[g.followupsurvey == 1]
    for y, ylab in YS.items():
        lo, hi = lee_bounds(g, y)
        rows.append({"group": name, "outcome": ylab,
                     "ITT_respondents_only": neyman_strat(resp[y], resp["any"], resp.district)[0],
                     "Lee_lower": lo, "Lee_upper": hi})
lee = pd.DataFrame(rows)
lee.to_csv(TABLES / "reanalysis_lee.csv", index=False)
print(lee.round(3).to_string(index=False))
print("   If the bounds include 0, attrition alone could create or hide an effect of this size.")
