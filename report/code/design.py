"""
design.py — design-based (randomization) helpers for the re-analysis scripts 07-09.

What: Neyman difference in means (pooled and stratified), a Fisher randomization test that
      re-draws the voucher WITHIN district, and Lin's covariate-adjusted estimator with HC2
      standard errors.
Why:  the replication scripts use utils.regress() (village-clustered OLS/2SLS, to match
      Stata). The re-analysis instead treats the voucher as a randomized experiment and does
      inference from the randomization itself (Ding Ch 3-6). These estimators are not
      regressions with clustered SEs, so they live here instead of in utils.regress().
      Kept in one file so 07, 08 and 09 all use exactly the same code.

Why stratify by district? P(any voucher) differs by district (Mchinji 83%, Balaka 88%,
Rumphi 64%) and outcomes also differ by district (condom purchase: Balaka 40%, Rumphi 10%).
So district is a randomization stratum; the pooled difference in means is confounded by
district (it gives +0.07 for condom purchase; within each district the difference is ~0).

Textbook (Ding, A First Course in Causal Inference; PDF page = printed page + 26):
  Neyman, CRE: Theorem 4.1, p.70.   Stratified estimator and variance: Ch 5, p.85-98.
  FRT: Ch 3, p.51-54 (and Ch 5 for the stratified version).   Lin: Ch 6, p.111-117.
"""
import numpy as np
import statsmodels.api as sm


# ---------------------------------------------------------------- Neyman
def neyman(y, z):
    """Pooled difference in means, treating the sample as ONE completely randomized
    experiment (Theorem 4.1):  tau = ybar1 - ybar0,  V = s1^2/n1 + s0^2/n0 (conservative)."""
    y, z = np.asarray(y, float), np.asarray(z, int)
    y1, y0 = y[z == 1], y[z == 0]
    return y1.mean() - y0.mean(), np.sqrt(y1.var(ddof=1) / len(y1) + y0.var(ddof=1) / len(y0))


def neyman_strat(y, z, strata):
    """Stratified estimator (Ch 5): weight each district's difference in means by its share
    of the sample.   tau_S = sum_k pi_k tau_k,   V_S = sum_k pi_k^2 (s1k^2/n1k + s0k^2/n0k).

    Returns (estimate, SE, small_cell). small_cell = True if some district has fewer than 5
    units in an arm: that arm's variance is then estimated from almost nothing (with 1 unit
    it is set to 0), so the SE cannot be trusted. This happens for the HIV-positive
    subsample (only 2 unvouchered people in Balaka, both with the same outcome).
    """
    y, z, s = np.asarray(y, float), np.asarray(z, int), np.asarray(strata)
    tau, var, small = 0.0, 0.0, False
    for k in np.unique(s):
        y1, y0 = y[(s == k) & (z == 1)], y[(s == k) & (z == 0)]
        if len(y1) == 0 or len(y0) == 0:
            raise ValueError(f"stratum {k} has an empty arm")
        pk = np.mean(s == k)
        tau += pk * (y1.mean() - y0.mean())
        small |= min(len(y1), len(y0)) < 5
        v1 = y1.var(ddof=1) if len(y1) > 1 else 0.0
        v0 = y0.var(ddof=1) if len(y0) > 1 else 0.0
        var += pk ** 2 * (v1 / len(y1) + v0 / len(y0))
    return tau, np.sqrt(var), small


# ---------------------------------------------------------------- FRT
def permute_within(z, strata, n_draws, seed):
    """n_draws x n matrix: each row re-draws the voucher by shuffling z inside each district
    (same number of vouchers per district as actually happened)."""
    rng = np.random.default_rng(seed)
    z, s = np.asarray(z, int), np.asarray(strata)
    Z = np.tile(z, (n_draws, 1))
    for k in np.unique(s):
        idx = np.where(s == k)[0]
        keys = rng.random((n_draws, len(idx)))
        Z[:, idx] = z[idx][np.argsort(keys, axis=1)]
    return Z


def strat_diff_many(y, Z, strata):
    """Stratified difference in means for every assignment (row) in Z, vectorized."""
    y, s = np.asarray(y, float), np.asarray(strata)
    out = np.zeros(Z.shape[0])
    for k in np.unique(s):
        m = s == k
        Zk, yk = Z[:, m], y[m]
        n1 = Zk.sum(1)
        out += m.mean() * (Zk @ yk / n1 - (1 - Zk) @ yk / (m.sum() - n1))
    return out


def strat_rank_many(y, Z, strata):
    """Stratified Wilcoxon statistic for every row of Z: within each district, rank y, sum
    the ranks of vouchered people, subtract the null mean, divide by (n_k + 1). Robust to
    the few heavy condom buyers (numcond is mostly 0 or 3)."""
    from scipy.stats import rankdata
    y, s = np.asarray(y, float), np.asarray(strata)
    out = np.zeros(Z.shape[0])
    for k in np.unique(s):
        m = s == k
        r, Zk, nk = rankdata(y[m]), Z[:, m], m.sum()
        out += (Zk @ r - Zk.sum(1) * (nk + 1) / 2) / (nk + 1)
    return out


def frt_pvalue(t_obs, t_draws):
    """Two-sided Monte Carlo p-value: (1 + #{|T*| >= |T_obs|}) / (1 + M)."""
    return (1 + np.sum(np.abs(t_draws) >= abs(t_obs) - 1e-12)) / (1 + len(t_draws))


def frt(y, z, strata, n_draws=10_000, seed=156):
    """FRT of the sharp null 'the voucher changes nobody's outcome', re-drawing the voucher
    within district. Returns dict with p-values for the stratified difference in means,
    the studentized version (Ding recommends it, Ch 8), and the stratified rank statistic."""
    y, z, s = np.asarray(y, float), np.asarray(z, int), np.asarray(strata)
    Z = permute_within(z, s, n_draws, seed)
    d_obs = strat_diff_many(y, z[None, :], s)[0]
    d_all = strat_diff_many(y, Z, s)
    r_obs = strat_rank_many(y, z[None, :], s)[0]
    r_all = strat_rank_many(y, Z, s)
    # studentized: divide by the stratified Neyman SE of each draw (slower: loop)
    se_obs = neyman_strat(y, z, s)[1]
    t_all = np.array([d / max(neyman_strat(y, zz, s)[1], 1e-12) for d, zz in zip(d_all, Z)])
    return {"p_diff": frt_pvalue(d_obs, d_all),
            "p_studentized": frt_pvalue(d_obs / max(se_obs, 1e-12), t_all),
            "p_rank": frt_pvalue(r_obs, r_all)}


# ---------------------------------------------------------------- Lin
def lin(y, z, X):
    """Lin (2013) estimator (Ding Ch 6): OLS of y on 1, z, centered X, z * centered X;
    the coefficient on z is the effect, with the HC2 robust SE (which equals Neyman's
    variance when X is empty). Returns (estimate, HC2 SE)."""
    y, z, X = np.asarray(y, float), np.asarray(z, float), np.asarray(X, float)
    Xc = X - X.mean(axis=0)
    design = np.column_stack([np.ones(len(z)), z, Xc, Xc * z[:, None]])
    res = sm.OLS(y, design).fit(cov_type="HC2")
    return res.params[1], res.bse[1]
