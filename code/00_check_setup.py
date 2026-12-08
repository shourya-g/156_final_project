"""
00_check_setup.py — sanity check of the environment and the raw data.

What: loads the raw AEA data, rebuilds the paper's main sample with the exact rule from the
      author's .do file (line 67), and prints sample sizes next to the paper's numbers.
Why:  a quick way for each team member to confirm that their setup works and reads the data
      the same way, before any analysis. This is NOT part of the analysis.
Input:  data/raw/113268-V1/Thornton-HIV-Testing-Data.dta
Output: printed checks only (nothing written).

Run:  .venv/bin/python code/00_check_setup.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "113268-V1" / "Thornton-HIV-Testing-Data.dta"

df = pd.read_stata(RAW, convert_categoricals=False)

# Main sample, as in the .do file:
#   gen MainSample = 1 if test2004==1 & age!=. & villnum!=. & tinc!=. & distvct!=.
#                         & hiv2004!=-1 & followup_test!=1
# Note: in Stata, missing != 1 is TRUE, and NaN != 1 is also True in pandas, so this matches.
main = df[
    (df["test2004"] == 1)
    & df["age"].notna()
    & df["villnum"].notna()
    & df["tinc"].notna()
    & df["distvct"].notna()
    & (df["hiv2004"] != -1)
    & (df["followup_tested"] != 1)
]
followup = main[main["followupsurvey"] == 1]
iv_sample = followup[followup["hadsex12"] == 1]  # Tables 6-7: sexually active at baseline

checks = [
    ("Main sample (Table 1A)", len(main), 2812),
    ("Villages in main sample", main["villnum"].nunique(), 119),
    ("Follow-up sample (Table 1A)", len(followup), 1524),
    ("IV sample: follow-up & had sex (Table 7)", len(iv_sample), 1008),
    ("  of which HIV-positive (Table 8A)", int(iv_sample["hiv2004"].sum()), 52),
]
print(f"{'Check':45s} {'ours':>6s} {'paper':>6s}")
for name, ours, paper in checks:
    flag = "OK" if ours == paper else "DIFFERENT"
    print(f"{name:45s} {ours:6d} {paper:6d}  {flag}")

usd = main["tinc"] * 0.009456  # Kwacha -> US dollars, as in the .do file (line 17)
print(f"\nMean incentive: ${usd.mean():.2f} (paper: $1.01)")
print(f"Share learning results with no incentive: {main.loc[main['tinc'] == 0, 'got'].mean():.2f} (paper: 0.34)")
