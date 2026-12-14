"""
08_reanalysis_iv.py — re-analysis, part 2: noncompliance and IV with ONE binary instrument
(PLAN 4.5, 4.6, 4.7, 4.8, 4.9, 4.10).

What:
  4.5 Compliance types. Compliers learn their result only if they get a voucher; always-
      takers learn it anyway; never-takers never do. Their shares, and the average baseline
      characteristics of compliers.
  4.6 Wald / LATE (= CACE) with Z = any voucher, D = got, by HIV status, stratified by
      district: LATE = ITT on Y / ITT on D. SEs by the delta method and by a stratified
      bootstrap.
  4.7 2SLS just-identified (one instrument) vs the paper's 2SLS with 20 instruments,
      using utils.regress (village-clustered, like the paper).
  4.8 Weak-IV-robust inference for HIV-positives: Fieller-Anderson-Rubin (FAR) confidence
      set, plus an FRT version of the same idea (valid in small samples).
  4.9 Voucher terms vs distance terms as separate instrument sets in the paper's Table 7
      specification: the two sets move different people (different compliers).
  4.10 IV inequalities for the binary outcome `anycond`: testable implications of the IV
      assumptions.
Why:  Thornton's IV uses 20 instruments; the course's IV framework (Ding Ch 21-23) starts
      from one binary instrument, where every assumption has a clear meaning and the LATE
      is a simple ratio. If the HIV+ result is real, it should survive this simpler
      analysis; if it cannot be estimated this way, we need to say why (weak instrument:
      only 10 HIV+ people drew no voucher).
      Assumptions (Ding 21.1-21.3): Z randomized (within district); monotonicity (a voucher
      never stops anyone from learning their result); exclusion (the voucher changes
      condom purchases only by changing whether people learn their result).
Textbook (Ding; PDF pages): LATE Theorem 21.1 p.310; covariates Sec 21.3 p.313; weak IV and
      FAR Sec 21.4.2 p.314-316; compliance mixtures Theorem 22.1 p.328; IV inequalities
      Theorem 22.2 p.330; TSLS Def 23.3 p.347; one IV: TSLS = ratio, Theorem 23.1 p.350.
Input:  data/clean/analysis_main.csv; helpers in design.py, utils.py
Output: output/tables/reanalysis_compliers.csv, reanalysis_late.csv, reanalysis_tsls.csv,
        reanalysis_far.csv, reanalysis_instrument_sets.csv, reanalysis_iv_inequalities.csv,
        output/figures/fig_far_hivpos.pdf/.png
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from design import neyman_strat, permute_within, strat_diff_many, frt_pvalue
from utils import (BLUE, GRAY, ORANGE, TABLES, joint_F, load_clean, regress, save_fig,
                   set_plot_style)

SEED = 156
iv = load_clean("iv").reset_index(drop=True)
TABLES.mkdir(parents=True, exist_ok=True)
pd.set_option("display.width", 220)
GROUPS = {"All (n=1,008)": iv, "HIV-negative": iv[iv.hiv2004 == 0].reset_index(drop=True),
          "HIV-positive": iv[iv.hiv2004 == 1].reset_index(drop=True)}
YS = {"anycond": "Bought any condoms", "numcond": "Number of condoms"}


def itt(g, y):
    """Stratified (by district) effect of the voucher on column y: (estimate, SE, small_cell)."""
    return neyman_strat(g[y], g["any"], g.district)


# ================================================================== 4.5 compliance types
print("4.5  Compliance types (shares within district, averaged with district weights)")
rows = []
for name, g in GROUPS.items():
    pc = itt(g, "got")[0]                                        # compliers = effect on D
    pa = sum(len(h) / len(g) * h.loc[h["any"] == 0, "got"].mean() for _, h in g.groupby("district"))
    pn = sum(len(h) / len(g) * (1 - h.loc[h["any"] == 1, "got"].mean()) for _, h in g.groupby("district"))
    row = {"group": name, "n": len(g), "compliers": pc, "always_takers": pa, "never_takers": pn}
    # Complier mean of a baseline X (Ding Thm 22.1 logic): effect of Z on D*X / effect on D
    for x in ["male", "age", "educ2004", "rumphi"]:
        h = g.dropna(subset=[x]).assign(DX=lambda t: t.got * t[x])
        row[f"compliers_mean_{x}"] = itt(h, "DX")[0] / itt(h, "got")[0]
        row[f"everyone_mean_{x}"] = h[x].mean()
    rows.append(row)
comp = pd.DataFrame(rows)
comp.to_csv(TABLES / "reanalysis_compliers.csv", index=False)
print(comp.round(3).T.to_string())
print("   (HIV+ complier means are noisy; values outside the possible range signal a weak first stage.)")

# ================================================================== 4.6 Wald / LATE
print("\n4.6  LATE = ITT_Y / ITT_D (stratified), delta-method and bootstrap SEs")


def bootstrap_late(g, y, B=2000, seed=SEED):
    """Resample people within each district x voucher cell (keeps the design), recompute."""
    rng = np.random.default_rng(seed)
    cells = [h.index.to_numpy() for _, h in g.groupby(["district", "any"])]
    out = np.empty(B)
    for b in range(B):
        gb = g.loc[np.concatenate([rng.choice(c, len(c)) for c in cells])]
        den = itt(gb, "got")[0]
        out[b] = itt(gb, y)[0] / den if abs(den) > 1e-9 else np.nan
    return out


rows = []
for name, g in GROUPS.items():
    itt_d, se_d, _ = itt(g, "got")
    for y, ylab in YS.items():
        itt_y, se_y, small = itt(g, y)
        late = itt_y / itt_d
        # delta method: LATE solves ITT(Y - LATE*D) = 0, so SE = SE(ITT of Y - LATE*D) / ITT_D
        se_delta = neyman_strat(g[y] - late * g.got, g["any"], g.district)[1] / abs(itt_d)
        bs = bootstrap_late(g, y)
        rows.append({"group": name, "outcome": ylab, "ITT_D": itt_d, "ITT_D_se": se_d,
                     "first_stage_t2": (itt_d / se_d) ** 2, "ITT_Y": itt_y, "ITT_Y_se": se_y,
                     "LATE": late, "se_delta": se_delta,
                     "ci_delta": f"[{late - 1.96 * se_delta:.2f}, {late + 1.96 * se_delta:.2f}]",
                     "ci_bootstrap": f"[{np.nanpercentile(bs, 2.5):.2f}, {np.nanpercentile(bs, 97.5):.2f}]",
                     "small_cell": small})
late_df = pd.DataFrame(rows)
late_df.to_csv(TABLES / "reanalysis_late.csv", index=False)
print(late_df.drop(columns=["ITT_D_se", "ITT_Y_se"]).round(3).to_string(index=False))

# ================================================================== 4.7 TSLS: 1 vs 20 instruments
print("\n4.7  TSLS: just-identified (Z = any) vs the paper's 20 instruments (village-clustered)")
BASE = ["any", "amount", "amount2", "dist", "dist2"]
Z20 = BASE + [f"{z}_male" for z in BASE] + [f"{z}_male_hiv" for z in BASE] + [f"{z}_hiv" for z in BASE]
CONTROLS = ["hiv2004", "male", "age", "age2", "simaverage", "rumphi"]
ENDOG = ["got", "got_hiv"]
iv["any_hiv"] = iv["any"] * iv["hiv2004"]


def hiv_pos_effect(res):
    """HIV+ effect = b_got + b_got_hiv, clustered SE, p from t(G-1) (same as 04_replicate_iv)."""
    est = res.params["got"] + res.params["got_hiv"]
    V = res.cov.loc[ENDOG, ENDOG].values
    se = float(np.sqrt(np.ones(2) @ V @ np.ones(2)))
    return est, se, 2 * stats.t.sf(abs(est / se), res.n_clusters - 1)


specs = {
    "Paper: 20 instruments + controls (Table 7)": dict(exog=CONTROLS, instr=Z20),
    "Just-identified: any, any x HIV + controls": dict(exog=CONTROLS, instr=["any", "any_hiv"]),
    "Just-identified: any, any x HIV + HIV + district only": dict(exog=["hiv2004", "rumphi"],
                                                               instr=["any", "any_hiv"]),
}
rows = []
for sname, sp in specs.items():
    for y, ylab in YS.items():
        r = regress(iv, y, sp["exog"], endog=ENDOG, instruments=sp["instr"])
        est, se, p = hiv_pos_effect(r)
        fs_got = regress(iv, "got", sp["instr"] + sp["exog"])
        fs_gh = regress(iv, "got_hiv", sp["instr"] + sp["exog"])
        rows.append({"spec": sname, "outcome": ylab, "n_instruments": len(sp["instr"]),
                     "HIV-neg effect": r.params["got"], "HIV-neg se": r.std_errors["got"],
                     "HIV-pos effect": est, "HIV-pos se": se, "HIV-pos p": p,
                     "F got": joint_F(fs_got, sp["instr"])[0],
                     "F got x HIV": joint_F(fs_gh, sp["instr"])[0]})
tsls = pd.DataFrame(rows)
tsls.to_csv(TABLES / "reanalysis_tsls.csv", index=False)
print(tsls.round(3).to_string(index=False))

# ================================================================== 4.8 FAR sets
# For each candidate effect b: if b is the true LATE, then Y - b*D is not affected by Z.
# Keep every b for which we cannot reject "ITT of (Y - b D) = 0" at 5%.
print("\n4.8  Fieller-Anderson-Rubin 95% sets (Neyman version; FRT version for HIV+)")
GRID = {"anycond": np.linspace(-3, 3, 601), "numcond": np.linspace(-12, 12, 961)}
rows, curves = [], {}
for name, g in GROUPS.items():
    for y, ylab in YS.items():
        keep = []
        for b in GRID[y]:
            t, se, _ = neyman_strat(g[y] - b * g.got, g["any"], g.district)
            keep.append(abs(t) <= 1.96 * se)
        keep = np.array(keep)
        acc = GRID[y][keep]
        row = {"group": name, "outcome": ylab, "method": "Neyman FAR",
               "low": acc.min() if keep.any() else np.nan, "high": acc.max() if keep.any() else np.nan,
               "touches_grid_edge": bool(keep[0] or keep[-1])}
        rows.append(row)
        if name == "HIV-positive":   # FRT version: exact-in-spirit for n = 52
            Zp = permute_within(g["any"].to_numpy(), g.district.to_numpy(), 5000, SEED)
            z_obs = g["any"].to_numpy()[None, :]
            pv = []
            for b in GRID[y]:
                a = (g[y] - b * g.got).to_numpy()
                pv.append(frt_pvalue(strat_diff_many(a, z_obs, g.district)[0],
                                     strat_diff_many(a, Zp, g.district)))
            pv = np.array(pv)
            curves[y] = pv
            acc = GRID[y][pv > 0.05]
            rows.append({"group": name, "outcome": ylab, "method": "FRT-inverted",
                         "low": acc.min(), "high": acc.max(),
                         "touches_grid_edge": bool(pv[0] > 0.05 or pv[-1] > 0.05)})
far = pd.DataFrame(rows)
far.to_csv(TABLES / "reanalysis_far.csv", index=False)
print(far.round(2).to_string(index=False))
print("   touches_grid_edge = True means the set runs off the grid: it is unbounded, i.e. the data"
      " cannot rule out any effect size.")

set_plot_style()
fig, axes = plt.subplots(1, 2, figsize=(8, 3))
for ax, (y, ylab) in zip(axes, YS.items()):
    ax.plot(GRID[y], curves[y], color=ORANGE)
    ax.axhline(0.05, color=GRAY, ls="--", lw=1)
    ax.set_xlabel(f"Candidate effect b ({ylab.lower()})")
    ax.set_ylim(0, 1)
axes[0].set_ylabel("FRT p-value of 'Z has no effect on Y - bD'")
fig.suptitle("HIV-positive: every effect size has p > 0.05, so the 95% set is unbounded", fontsize=10)
save_fig(fig, "fig_far_hivpos")

# ================================================================== 4.9 voucher vs distance
print("\n4.9  Which instruments drive the paper's estimate? (Table 7 spec, number of condoms)")
INC = [z for z in Z20 if z.split("_")[0] in ("any", "amount", "amount2")]
DIS = [z for z in Z20 if z.split("_")[0] in ("dist", "dist2")]
rows = []
for sname, Zs in {"All 20 (paper)": Z20, "Voucher terms only (12)": INC,
                  "Distance terms only (8)": DIS}.items():
    for y, ylab in YS.items():
        r = regress(iv, y, CONTROLS, endog=ENDOG, instruments=Zs)
        est, se, p = hiv_pos_effect(r)
        rows.append({"instruments": sname, "outcome": ylab,
                     "HIV-neg effect": r.params["got"], "HIV-neg se": r.std_errors["got"],
                     "HIV-pos effect": est, "HIV-pos se": se, "HIV-pos p": p,
                     "F got": joint_F(regress(iv, "got", Zs + CONTROLS), Zs)[0],
                     "F got x HIV": joint_F(regress(iv, "got_hiv", Zs + CONTROLS), Zs)[0]})
sets = pd.DataFrame(rows)
sets.to_csv(TABLES / "reanalysis_instrument_sets.csv", index=False)
print(sets.round(3).to_string(index=False))

# ================================================================== 4.10 IV inequalities
# Ding Thm 22.2: under the IV assumptions, with binary Y, the effect of Z on each Q below
# must be >= 0. A clearly negative estimate would reject the IV assumptions.
print("\n4.10 IV inequalities for bought-any-condoms (effect of Z on Q must be >= 0)")
rows = []
for name, g in GROUPS.items():
    D, Y = g.got, g.anycond
    for qname, Q in {"D*Y": D * Y, "D*(1-Y)": D * (1 - Y), "(D-1)*Y": (D - 1) * Y,
                     "D+Y-D*Y": D + Y - D * Y}.items():
        t, se, small = neyman_strat(Q, g["any"], g.district)
        rows.append({"group": name, "Q": qname, "effect_of_Z": t, "se": se,
                     "one_sided_p_violation": stats.norm.cdf(t / se) if se > 0 else np.nan,
                     "small_cell": small})
ineq = pd.DataFrame(rows)
ineq.to_csv(TABLES / "reanalysis_iv_inequalities.csv", index=False)
print(ineq.round(3).to_string(index=False))
