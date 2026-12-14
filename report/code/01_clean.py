"""
01_clean.py — build the analysis samples and variables (Step 1: Data).

What: reads the raw AEA data, keeps the paper's main sample (2,812 people), converts the
      incentive to US dollars, and creates every variable the later scripts need:
      squared terms, interactions used as instruments, and flags for the follow-up and
      IV samples. Saves data/clean/analysis_main.csv.
Why:  one place where all "data cleaning" happens, following the author's .do file
      (lines 15-67) so our samples match the paper exactly. Later scripts only read the
      clean file, so they cannot accidentally use a different sample.
Input:  data/raw/113268-V1/Thornton-HIV-Testing-Data.dta (never modified)
Output: data/clean/analysis_main.csv, printed sample-size checks.

Sample rule (.do line 67): accepted an HIV test, has age / village / incentive / distance,
HIV result not indeterminate (-1), and not tested after the incentive enrollment ended.
"""
import pandas as pd

from utils import CLEAN_DATA, CLEAN_DIR, RAW_DATA, USD_PER_KWACHA

raw = pd.read_stata(RAW_DATA, convert_categoricals=False)
print(f"Raw data: {raw.shape[0]:,} rows x {raw.shape[1]} columns")

# ------------------------------------------------------------------ 1. main sample
# Note: Stata treats missing as +infinity, so `followup_tested != 1` keeps missing values;
# NaN != 1 is also True in pandas, so the rule below is identical to the .do file.
is_main = (
    (raw["test2004"] == 1)
    & raw["age"].notna()
    & raw["villnum"].notna()
    & raw["tinc"].notna()
    & raw["distvct"].notna()
    & (raw["hiv2004"] != -1)
    & (raw["followup_tested"] != 1)
)
df = raw[is_main].copy()

# ------------------------------------------------------------------ 2. treatment variables
# Incentive ("amount") in US dollars (.do line 17). `any` = 1 if a nonzero voucher.
df["amount"] = df["tinc"] * USD_PER_KWACHA
df["amount2"] = df["amount"] ** 2
df["dist"] = df["distvct"]               # km to the randomly placed results center
df["dist2"] = df["dist"] ** 2
# `under` (< 1.5 km) and `over` (>= 1.5 km) are already in the data; `over` = 1 - `under`.

# District dummies are in the data: rumphi, balaka (Mchinji is the omitted district).
df["district"] = df["site"].map({1: "Mchinji", 2: "Balaka", 3: "Rumphi"})

# ------------------------------------------------------------------ 3. samples
df["in_followup"] = (df["followupsurvey"] == 1).astype(int)       # Balaka + Rumphi, 2005
df["in_iv_sample"] = ((df["in_followup"] == 1) & (df["hadsex12"] == 1)).astype(int)
df["eligible_followup"] = (df["site"] != 1).astype(int)            # Table 1C sample

# ------------------------------------------------------------------ 4. interactions
# Treatment received for the IV analysis: D = got (learned HIV result) and got x HIV.
df["got_hiv"] = df["got"] * df["hiv2004"]
df["male_hiv"] = df["male"] * df["hiv2004"]

# Instruments as described in the paper (Tables 6-7 notes): any, amount, amount^2,
# distance, distance^2, each also interacted with male, HIV, and male x HIV -> 20 instruments.
BASE_Z = ["any", "amount", "amount2", "dist", "dist2"]
for z in BASE_Z:
    df[f"{z}_male"] = df[z] * df["male"]
    df[f"{z}_hiv"] = df[z] * df["hiv2004"]
    df[f"{z}_male_hiv"] = df[z] * df["male"] * df["hiv2004"]

# The .do file's (older) instrument set uses `under` instead of the distance terms.
for z in ["under"]:
    df[f"{z}_male"] = df[z] * df["male"]
    df[f"{z}_hiv"] = df[z] * df["hiv2004"]
    df[f"{z}_male_hiv"] = df[z] * df["male"] * df["hiv2004"]

# Table 5-style interactions (used for robustness / heterogeneity only)
df["any_male"] = df["any"] * df["male"]
df["over_any"] = df["over"] * df["any"]

# ------------------------------------------------------------------ 5. save + checks
keep = [
    # ids / design
    "villnum", "zone", "site", "district", "rumphi", "balaka", "simaverage",
    # randomized instruments
    "tinc", "Ti", "any", "amount", "amount2", "dist", "dist2", "under", "over",
    # treatment received + effect modifier
    "got", "hiv2004", "got_hiv", "male_hiv",
    # baseline covariates
    "male", "age", "age2", "mar", "educ2004", "land2004", "tb", "thinktreat", "a8",
    "hadsex12", "eversex", "usecondom04", "timeshadsex_s",
    "T_final_result_gc", "T_final_result_ct", "T_final_trichresult",
    # follow-up outcomes
    "followupsurvey", "anycond", "numcond", "bought", "havesex_fo", "numsex_fo",
    "likelihoodhiv_fo",
    # flags
    "in_followup", "in_iv_sample", "eligible_followup",
    # interactions
    "any_male", "over_any",
] + [c for c in df.columns if c.endswith(("_male", "_hiv", "_male_hiv")) and c not in
     ("got_hiv", "male_hiv", "any_male")]
keep = list(dict.fromkeys(keep))  # drop duplicates, keep order

CLEAN_DIR.mkdir(parents=True, exist_ok=True)
df[keep].to_csv(CLEAN_DATA, index=False)

checks = [
    ("Main sample", len(df), 2812),
    ("Villages", df["villnum"].nunique(), 119),
    ("Results centers (zones)", df["zone"].nunique(), 16),
    ("Eligible for follow-up (Balaka+Rumphi)", int(df["eligible_followup"].sum()), 2021),
    ("Follow-up sample", int(df["in_followup"].sum()), 1524),
    ("IV sample (follow-up & had sex 2004)", int(df["in_iv_sample"].sum()), 1008),
    ("  HIV-positive in IV sample", int(df.loc[df.in_iv_sample == 1, "hiv2004"].sum()), 52),
    ("  villages in IV sample", df.loc[df.in_iv_sample == 1, "villnum"].nunique(), 57),
]
print(f"\n{'Check':42s} {'ours':>6s} {'paper':>6s}")
for name, ours, paper in checks:
    print(f"{name:42s} {ours:6d} {paper:6d}  {'OK' if ours == paper else 'DIFFERENT'}")
print(f"\nSaved {CLEAN_DATA.relative_to(CLEAN_DATA.parents[2])} ({len(keep)} columns)")
