"""
utils.py — shared helpers used by all analysis scripts.

What: file paths, loading the cleaned data, one regression function (OLS and IV/2SLS with
      village-clustered standard errors, like Stata's `reg/ivreg ..., robust cluster(villnum)`),
      a cluster-robust joint F-test, and a small "replication check" recorder that stores
      paper vs. our numbers.
Why:  every table uses the same regression setup; keeping it in one place means both of us
      (and the report's code appendix) use exactly the same method.

Regression library: linearmodels' IV2SLS. OLS is the special case with no instruments.
With cov_type="clustered" and debiased=True it applies the same small-sample correction as
Stata, G/(G-1) * (N-1)/(N-K), so standard errors are directly comparable to the paper.
(We checked that it gives identical SEs to pyfixest's CRV1; see 03_replicate_table4.py.)
"""
from pathlib import Path

import numpy as np
import pandas as pd
from linearmodels.iv import IV2SLS
from scipy import stats

# ---------------------------------------------------------------- paths
ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw" / "113268-V1"
RAW_DATA = RAW_DIR / "Thornton-HIV-Testing-Data.dta"
RAW_THEORY = RAW_DIR / "Theoretical-Dist.-of-Incentives.dta"
CLEAN_DIR = ROOT / "data" / "clean"
CLEAN_DATA = CLEAN_DIR / "analysis_main.csv"
TABLES = ROOT / "output" / "tables"
FIGURES = ROOT / "output" / "figures"

USD_PER_KWACHA = 0.009456  # exchange rate used in the .do file (line 17)
DISTRICTS = {1: "Mchinji", 2: "Balaka", 3: "Rumphi"}


def load_clean(sample="main"):
    """Load the cleaned main sample (built by 01_clean.py).

    sample = "main"     -> 2,812 people who tested (Tables 2-5)
             "followup" -> 1,524 re-interviewed in Balaka/Rumphi
             "iv"       -> 1,008 re-interviewed AND sexually active at baseline (Tables 6-7)
    """
    if not CLEAN_DATA.exists():
        raise FileNotFoundError("Run code/01_clean.py first.")
    df = pd.read_csv(CLEAN_DATA)
    if sample == "main":
        return df
    if sample == "followup":
        return df[df["in_followup"] == 1].copy()
    if sample == "iv":
        return df[df["in_iv_sample"] == 1].copy()
    raise ValueError(sample)


# ---------------------------------------------------------------- regressions
def regress(data, y, exog, endog=None, instruments=None, cluster="villnum", fe=None):
    """OLS (if endog is None) or 2SLS, with cluster-robust SEs (Stata-style correction).

    y: outcome name; exog: list of exogenous regressors (constant added automatically);
    endog / instruments: lists for IV; fe: optional column for fixed effects (added as
    dummies, e.g. fe="zone" for results-center fixed effects).
    Rows with any missing value are dropped (like Stata).
    Returns a linearmodels result (use .params, .std_errors, .pvalues, .nobs).
    """
    endog = endog or []
    instruments = instruments or []
    cols = [y] + exog + endog + instruments + [cluster] + ([fe] if fe else [])
    d = data[list(dict.fromkeys(cols))].dropna()
    X = d[exog].assign(const=1.0)
    if fe:
        dummies = pd.get_dummies(d[fe], prefix=fe, drop_first=True, dtype=float)
        X = pd.concat([X, dummies], axis=1)
    res = IV2SLS(
        d[y],
        X,
        d[endog] if endog else None,
        d[instruments] if instruments else None,
    ).fit(cov_type="clustered", clusters=d[cluster], debiased=True)
    res.n_clusters = d[cluster].nunique()
    return res


def joint_F(res, terms):
    """Cluster-robust Wald F-test that all coefficients in `terms` are zero.

    F = (Rb)' (R V R')^{-1} (Rb) / q, compared with F(q, G-1) like Stata's `test` after
    `reg ..., cluster()`. Used for balance tests and first-stage strength.
    """
    b = res.params[terms].values
    V = res.cov.loc[terms, terms].values
    q = len(terms)
    F = float(b @ np.linalg.solve(V, b)) / q
    p = 1 - stats.f.cdf(F, q, res.n_clusters - 1)
    return F, p


def stars(p):
    return "***" if p < 0.01 else "**" if p < 0.05 else "*" if p < 0.10 else ""


def coef_table(results, terms, labels=None, extra_rows=None):
    """Side-by-side 'coef (se)' table for several fitted models, like a paper table.

    results: dict {column name: fitted result}; terms: rows to show.
    """
    labels = labels or {}
    rows = {}
    for t in terms:
        c_row, s_row = {}, {}
        for col, r in results.items():
            if t in r.params.index:
                c_row[col] = f"{r.params[t]:.3f}{stars(r.pvalues[t])}"
                s_row[col] = f"({r.std_errors[t]:.3f})"
            else:
                c_row[col], s_row[col] = "", ""
        rows[labels.get(t, t)] = c_row
        rows[" " * len(rows)] = s_row  # unique blank label for the SE row
    rows["Observations"] = {c: f"{int(r.nobs):,}" for c, r in results.items()}
    rows["R2"] = {c: f"{r.rsquared:.2f}" for c, r in results.items()}
    for name, vals in (extra_rows or {}).items():
        rows[name] = vals
    return pd.DataFrame(rows).T


# ---------------------------------------------------------------- figures
# Colors from a colorblind-checked categorical palette (slot 1 blue, slot 2 orange).
BLUE, ORANGE, GRAY, INK = "#257de0", "#f47230", "#9c9c9c", "#333333"


def set_plot_style():
    """One consistent, quiet style for all report figures."""
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "figure.dpi": 150, "savefig.bbox": "tight", "font.size": 10,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": GRAY, "axes.labelcolor": INK, "text.color": INK,
        "xtick.color": INK, "ytick.color": INK,
        "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6,
        "axes.axisbelow": True, "lines.linewidth": 2, "legend.frameon": False,
    })


def save_fig(fig, name):
    """Save as PDF (for LaTeX) and PNG (for slides / quick viewing)."""
    FIGURES.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES / f"{name}.pdf")
    fig.savefig(FIGURES / f"{name}.png")


def mean_ci(s):
    """Mean and 95% CI half-width (normal approximation) of a 0/1 or numeric series."""
    s = s.dropna()
    return s.mean(), 1.96 * s.std(ddof=1) / np.sqrt(len(s)), len(s)


# ---------------------------------------------------------------- replication check
class RepCheck:
    """Collects 'paper number vs our number' rows for output/tables/replication_check.csv.

    status: 'match'   if |ours - paper| <= tolerance (default 0.0015: paper rounds to 3 dp),
            'close'   if within 10% (relative) or 0.01 (absolute),
            'differs' otherwise. We never change code to force a match; we explain gaps.
    """

    def __init__(self, script):
        self.script = script
        self.rows = []

    def add(self, table, column, item, paper, ours, kind="coef", tol=0.0015, note=""):
        diff = ours - paper
        if abs(diff) <= tol:
            status = "match"
        elif abs(diff) <= max(0.01, 0.10 * abs(paper)):
            status = "close"
        else:
            status = "differs"
        self.rows.append(dict(table=table, column=column, item=item, kind=kind,
                              paper=paper, ours=round(ours, 4), diff=round(diff, 4),
                              status=status, script=self.script, note=note))

    def add_model(self, table, column, res, paper_dict, note=""):
        """paper_dict = {term: (coef, se)} — adds both the coefficient and its SE."""
        for term, (pc, pse) in paper_dict.items():
            self.add(table, column, term, pc, res.params[term], "coef", note=note)
            if pse is not None:
                self.add(table, column, term, pse, res.std_errors[term], "se", note=note)

    def save(self):
        TABLES.mkdir(parents=True, exist_ok=True)
        out = pd.DataFrame(self.rows)
        out.to_csv(TABLES / f"repcheck_{self.script}.csv", index=False)
        summary = out["status"].value_counts().to_dict()
        print(f"\nReplication check ({self.script}): {summary}")
        return out
