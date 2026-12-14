"""
02_summary_stats.py — Table 1 (panels A, B) and Table 2: sample sizes and summary statistics.

What: (1) Table 1A: panel attrition, test acceptance and sample sizes;
      (2) Table 1B: who accepts an HIV test (OLS of test2004 on covariates, all offered);
      (3) Table 2: means and SDs of key variables in the main sample (2,812) and the
          follow-up sample (1,524), next to the paper's numbers.
Why:  rubric "Data" section — describe the data and replicate/interpret summary statistics.
      Table 1B also speaks to external validity (who is in the sample at all).
Input:  raw .dta (Table 1A/1B need people outside the main sample) and data/clean/.
Output: output/tables/table1ab.csv, table2_summary.csv, repcheck_02.csv
"""
import numpy as np
import pandas as pd

from utils import RAW_DATA, TABLES, RepCheck, load_clean, regress

rc = RepCheck("02")
raw = pd.read_stata(RAW_DATA, convert_categoricals=False)
main = load_clean("main")
fol = load_clean("followup")

# ------------------------------------------------------------------ Table 1A
# .do lines 70-81. m1out/m2out == 2 means "completed survey" in 1998 / 2001.
inter98 = raw["m1out"] == 2
t1a = {
    "Share of 1998 adults interviewed in 2001": ((raw["m2out"] == 2) & inter98).sum() / inter98.sum(),
    "Share of 1998 adults interviewed in 2004": ((raw["survey2004"] == 1) & inter98).sum() / inter98.sum(),
    "Main sample (accepted test, covariates)": len(main),
    "Follow-up sample": len(fol),
    "Share accepting an HIV test": raw["test2004"].mean(),  # mean over those offered a test
    "Share of main sample (Balaka+Rumphi) re-interviewed":
        main.loc[main.eligible_followup == 1, "in_followup"].mean(),
}
paper_1a = [0.78, 0.72, 2812, 1524, 0.91, 0.75]
for (name, ours), paper in zip(t1a.items(), paper_1a):
    rc.add("1A", "", name, paper, float(ours), "stat", tol=0.006)

# ------------------------------------------------------------------ Table 1B
# .do line 84: reg test2004 male age age2 mar tb rumphi balaka (everyone offered a test).
# Column 2 adds thinktreat and `likenow` (belief of being HIV+). `likenow` is NOT in the
# public data, so we approximate it with a8 (prior belief): 1 if any likelihood or
# "don't know", 0 if "no likelihood" (same coding as .do lines 316-317). Flagged in notes.
raw["likely_hiv"] = np.where(raw["a8"].isna() | (raw["a8"] == 99), np.nan,
                             (raw["a8"] != 0).astype(float))
X1 = ["male", "age", "age2", "mar", "tb", "rumphi", "balaka"]
t1b_1 = regress(raw, "test2004", X1)
t1b_2 = regress(raw, "test2004", X1 + ["thinktreat", "likely_hiv"])
rc.add_model("1B", "(1)", t1b_1, {"male": (-0.004, 0.009), "age": (0.002, 0.003),
                                  "mar": (-0.02, 0.017), "tb": (0.062, 0.011)})
rc.add("1B", "(1)", "N", 3141, t1b_1.nobs, "n", tol=0)
rc.add_model("1B", "(2)", t1b_2, {"male": (-0.002, 0.008), "age": (0.003, 0.002),
                                  "mar": (-0.030, 0.013), "tb": (0.047, 0.010),
                                  "thinktreat": (-0.012, 0.012), "likely_hiv": (-0.007, 0.010)},
             note="likely_hiv approximates missing variable `likenow`")
rc.add("1B", "(2)", "N", 2682, t1b_2.nobs, "n", tol=0, note="likenow approximated")

t1ab = pd.DataFrame({
    "Table 1A item": list(t1a.keys()),
    "ours": [round(float(v), 3) for v in t1a.values()],
    "paper": paper_1a,
})
t1ab.to_csv(TABLES / "table1a.csv", index=False)
pd.DataFrame({
    "(1) coef": t1b_1.params.round(3), "(1) se": t1b_1.std_errors.round(3),
    "(2) coef": t1b_2.params.round(3), "(2) se": t1b_2.std_errors.round(3),
}).to_csv(TABLES / "table1b.csv")
print("Table 1A:\n", t1ab.to_string(index=False))
print(f"\nTable 1B: N = {t1b_1.nobs:,} / {t1b_2.nobs:,}; "
      f"prior HIV test coef = {t1b_1.params['tb']:.3f} ({t1b_1.std_errors['tb']:.3f})")

# ------------------------------------------------------------------ Table 2
# .do lines 99-136. Each entry: (label, function giving the series for a sample, paper values
# (full mean, full sd, follow-up mean, follow-up sd)). STI results coded 8 = indeterminate.
def col(v, cond=None):
    return lambda d: d.loc[cond(d), v] if cond else d[v]

T2 = [
    ("Panel A: Male", col("male"), (0.46, 0.50, 0.46, 0.50)),
    ("Age", col("age"), (33.4, 13.66, 34.6, 14.30)),
    ("Married", col("mar"), (0.71, 0.45, 0.72, 0.45)),
    ("Years of education", col("educ2004"), (3.6, 3.70, 3.8, 3.80)),
    ("Owns land", col("land2004"), (0.73, 0.44, 0.74, 0.44)),
    ("Panel B: HIV positive", col("hiv2004"), (0.063, 0.24, 0.048, 0.21)),
    ("Gonorrhea positive", col("T_final_result_gc", lambda d: d.T_final_result_gc < 8), (0.032, 0.18, 0.034, 0.18)),
    ("Chlamydia positive", col("T_final_result_ct", lambda d: d.T_final_result_ct < 8), (0.003, 0.06, 0.004, 0.06)),
    ("Trichomoniasis positive (women)", col("T_final_trichresult"), (0.024, 0.15, 0.014, 0.12)),
    ("Ever had HIV test before 2004", col("tb"), (0.181, 0.385, 0.217, 0.412)),
    ("Thinks ARV treatment available in 5 yrs", col("thinktreat"), (0.341, 0.474, 0.372, 0.484)),
    ("Had sex in 2004", col("hadsex12"), (0.761, 0.43, 0.759, 0.43)),
    ("Used condom in 2004", col("usecondom04"), (0.210, 0.41, 0.210, 0.41)),
    ("Sex acts per month (if > 0)", col("timeshadsex_s", lambda d: (d.timeshadsex_s != 88) & (d.timeshadsex_s != 0)), (5.104, 4.89, 5.104, 4.82)),
    ("Panel C: Incentive (US$)", col("amount"), (1.01, 0.90, 1.05, 0.91)),
    ("Distance to results center (km)", col("dist"), (2.02, 1.27, 2.20, 1.34)),
    ("Learned HIV result (got)", col("got"), (0.69, 0.46, 0.72, 0.45)),
    ("Learned result | no incentive", col("got", lambda d: d.amount == 0), (0.34, 0.47, 0.37, 0.48)),
]
T2_FOLLOWUP_ONLY = [
    ("Panel D: Bought condoms at follow-up", col("anycond"), (0.24, 0.43)),
    ("Number bought (if > 0)", col("numcond", lambda d: d.anycond == 1), (3.66, 2.18)),
    ("Reported buying condoms elsewhere", col("bought"), (0.08, 0.27)),
    ("Reported sex after VCT", col("havesex_fo"), (0.62, 0.49)),
]
# more than one partner: numsex_fo > 1 among those reporting 0/1+ partners (.do 134-135)
fol = fol.assign(more1_fo=np.where(fol.numsex_fo.isna(), np.nan, (fol.numsex_fo > 1).astype(float)))
T2_FOLLOWUP_ONLY.append(("Sex with > 1 partner after VCT", col("more1_fo"), (0.033, 0.18)))


def tol_for(x):
    """Tolerance = half a unit of the paper's last printed decimal (+ float slack)."""
    s = f"{x}"
    dp = len(s.split(".")[1]) if "." in s else 0
    return 0.5 * 10 ** (-dp) + 1e-9


rows = []
for label, f, (pm, ps, fm, fs) in T2:
    a, b = f(main).dropna(), f(fol).dropna()
    rows.append([label, a.mean(), a.std(), len(a), pm, ps, b.mean(), b.std(), len(b), fm, fs])
    for samp, ours, paper in [("full", a, (pm, ps)), ("follow-up", b, (fm, fs))]:
        rc.add("2", samp, label + " mean", paper[0], ours.mean(), "mean", tol=tol_for(paper[0]))
        rc.add("2", samp, label + " sd", paper[1], ours.std(), "sd", tol=tol_for(paper[1]))
for label, f, (fm, fs) in T2_FOLLOWUP_ONLY:
    b = f(fol).dropna()
    rows.append([label, np.nan, np.nan, np.nan, np.nan, np.nan, b.mean(), b.std(), len(b), fm, fs])
    rc.add("2", "follow-up", label + " mean", fm, b.mean(), "mean", tol=tol_for(fm))
    rc.add("2", "follow-up", label + " sd", fs, b.std(), "sd", tol=tol_for(fs))

t2 = pd.DataFrame(rows, columns=["variable", "full_mean", "full_sd", "full_n", "paper_full_mean",
                                 "paper_full_sd", "fu_mean", "fu_sd", "fu_n", "paper_fu_mean",
                                 "paper_fu_sd"])
t2.round(3).to_csv(TABLES / "table2_summary.csv", index=False)
pd.set_option("display.width", 200)
print("\nTable 2 (ours vs paper):")
print(t2[["variable", "full_mean", "paper_full_mean", "full_sd", "paper_full_sd",
          "fu_mean", "paper_fu_mean"]].round(3).to_string(index=False))

out = rc.save()
print(out[out.status != "match"][["table", "column", "item", "paper", "ours", "status"]].to_string(index=False))
