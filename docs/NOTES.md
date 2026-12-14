# Notes on the Paper, Data and Author Code

Working notes from the setup session (2026-12-07). Paper page numbers refer to the PMC
manuscript PDF in `docs/references/` (cite the AER version in the report). ".do line N"
refers to `data/raw/113268-V1/Thornton-HIV-Testing-AER.do`.

## 1. The paper in plain words

**Question 1 — demand:** Do people want to learn their HIV status, and how much do small
costs (distance) and small rewards (cash) matter? Common belief: fear/stigma keep people
away. **Answer:** small cash makes a huge difference. Without a voucher 34% came back for
results; *any* voucher (even ~10 cents) raised that by ~43 percentage points. Distance
matters too, but less (living > 1.5 km away: about −4 points, not significant).
→ Since rewards that small move behavior so much, the barrier can't be mainly psychological.

**Question 2 — impact:** Does learning your HIV status change sexual behavior (measured by
actually buying condoms two months later)? Simply comparing people who learned vs. didn't is
biased (people who choose to learn may be more careful anyway). **Design trick:** the
voucher and the distance were randomized, so they shift *who learns* for reasons unrelated
to the person → use them as **instruments** for "learned status".
**Answer:** among sexually active people, learning you're HIV-positive increases condom
purchases a bit (about 1.39 more condoms, p = 0.07; the printed 1.689 is the HIV+ minus HIV−
difference, not the HIV+ effect; based on only 52 HIV+
people); learning you're HIV-negative has no effect. Policy message: door-to-door testing is
an expensive way to raise condom demand; incentives are a cheap way to raise result pick-up.

**Causal structure (our notation, following Ding Ch 21):**
- Z = instrument: voucher (`any`, `tinc`) and distance (`distvct`) — randomized.
- D = treatment received: learned HIV result (`got`).
- Y = outcome: bought condoms from interviewer (`anycond`), number bought (`numcond`),
  reported buying elsewhere (`bought`), reported sex (`havesex_fo`).
- Part 1 of the paper (Tables 3–5) is the **ITT effect of Z on D** — a randomized experiment.
- Part 2 (Tables 6–8) is **IV / LATE**: effect of D on Y for compliers.

## 2. How the randomization worked (matters for which course method fits)

- **Incentive:** each respondent drew a token from a bag → **individual-level** randomization.
  The voucher distribution differed by district (Rumphi got one voucher; Mchinji/Balaka two),
  so P(any incentive) = 83% Mchinji, 88% Balaka, 64% Rumphi → **district = stratum**.
  Nurses gave out fewer zeros than planned (paper fn. 5, Figure 2; KS test rejects
  theoretical = actual). `Theoretical-Dist.-of-Incentives.dta` lets us redo that comparison.
- **Distance:** households were grouped into 16 **zones**; one tent location per zone was drawn
  at random. So distance is randomized at the **zone level (only 16 draws)**, and its
  distribution depends on where your house is in the zone → hence the control `simaverage`
  (average distance to 1,000 simulated tent locations; paper p. 8). Distance is a much
  weaker "experiment" than the incentive.
- **Follow-up** only in Balaka + Rumphi (Mchinji not re-interviewed). 75% response.

## 3. Data: key variables

Raw file: 4,820 rows × 44 columns. Main sample (.do line 67):
`test2004==1 & age!=. & villnum!=. & tinc!=. & distvct!=. & hiv2004!=-1 & followup_tested!=1`
→ **2,812** rows (exact match). `tinc` is in Kwacha; convert with `tinc*0.009456` (.do line 17).

| Role | Variable | Meaning / notes |
|---|---|---|
| Treatment received (D) | `got` | 1 = learned HIV result at VCT center |
| Instrument | `any` | 1 = nonzero voucher (= `tinc>0`) |
| Instrument | `tinc` | voucher amount (Kwacha → $ via ×0.009456); max $2.84 |
| Instrument | `Ti` | binned amount (0, 50, 100, 200, 300 Kwacha) |
| Instrument | `distvct` | km to assigned VCT center (straight line); 0.03–5.19 |
| Instrument | `under` / `over` | distance < / ≥ 1.5 km (`over = 1-under`) |
| Design control | `simaverage` | simulated avg distance in zone (`simave` in .do) |
| Design | `zone` | VCT center/zone (16) |
| Cluster | `villnum` | village (119 in main sample, 57 in IV sample) |
| Strata | `site`, `rumphi`, `balaka` | 1 Mchinji, 2 Balaka, 3 Rumphi |
| Covariates | `male`, `age`, `age2`, `mar`, `educ2004`, `land2004`, `tb` (prior HIV test), `thinktreat`, `a8` (prior belief) | baseline |
| Effect modifier | `hiv2004` | HIV+ (1), −1 = indeterminate (excluded) |
| Subsample | `hadsex12` | had sex in last 12 months at baseline (missing for ~17%) |
| Attrition | `followupsurvey` | interviewed at 2005 follow-up (`followupsu`) |
| Outcome (main) | `anycond` | bought any condoms from interviewer (= `numcond>0`) |
| Outcome | `numcond` | number of condoms bought (0–18) |
| Outcome | `bought` | **self-reported** buying condoms elsewhere in last 2 months |
| Outcome | `havesex_fo` | reported sex since baseline |
| Other | `likelihoodhiv_fo`, `numsex_fo`, STI results, `test2004`, `m1out`, `m2out`, `survey2004` | Tables 1, 2, 10–11 |

Facts: HIV+ = 176 in main sample (6.3%), 73 in follow-up, 52 in IV sample. Villages are
almost nested in zones (5 villages span 2 zones).

## 4. How each main table is built (.do file vs. published table)

**Big caveat:** the posted .do (v. March 13, 2008) is an older version than the published
tables. Where they differ, the published table is our target.

| Table | Sample | .do spec (lines) | Published spec | Match? |
|---|---|---|---|---|
| 1A sample sizes | all / main | `tab` commands (72–81) | 2,812; 1,524; 75% follow-up | ✓ sizes |
| 1B test acceptance | offered a test | `reg test2004 male age age2 mar tb rumphi balaka` (84–86) | same | likely ✓ |
| 1C follow-up attrition | main & Balaka/Rumphi (2,021) | `reg followupsur any tinc distvct male age age2 simave got hiv2004 rumphi` (90) | adds amount², distance² | ✗ |
| 2 summary stats | main / follow-up | `sum …` (99–136) | means/SDs | ✓ (spot-checked) |
| 3 balance | main | `reg X any tinc under rumphi balaka` (148–154) | any, amount, amount², distance, distance² | ✗ |
| 4 attendance | main (2,812) | OLS cols: (1) any; (2) +tinc; (3) +distvct, distvct², simave; (4) +over, simave (161–169); dprobit versions (172–180) | 5 OLS cols: (1) any; (2) +amount; (3) +amount²; (4) +dist, dist², simave; (5) +over 1.5 km, simave; + 5 probit cols | ✗ (no amount² in .do) |
| 5 heterogeneity | main / subsets | interactions with male, never-sex, over, HIV (185–206) | same idea | ~ |
| 6 first stage | IV sample (1,008) | `reg got` on {any, tinc, under} × {1, male, HIV, male×HIV} + controls (218–221) | {any, amount, amount², dist, dist²} × {1, male, HIV, male×HIV} = 20 instruments | ✗ |
| 7 IV effects | IV sample (1,008) | `ivreg Y (got hiv_got = 12 instruments) hiv2004 male age age2 simave rumphi` (227–242) | same structure, 20 instruments | ✗ instruments |
| 8 probit/biprobit | IV sample by HIV | OLS/IV + dprobit + 2-step probit (251–285) | biprobit with ρ fixed | skip (not course) |
| 9–11 | subsets | beliefs, sexual behavior | | low priority |

All regressions: `robust cluster(villnum)` → pyfixest `vcov={"CRV1": "villnum"}`
(Stata's small-sample correction; check that pyfixest's default matches).
Controls in Tables 4–7: `male age age2 hiv2004 simaverage` + district dummies (only
`rumphi` in the Balaka/Rumphi follow-up sample).

**Table 7 reading tip:** "Got results" = effect for HIV-negatives; "Got × HIV" = how much
bigger the effect is for HIV-positives. Effect for HIV-positives = sum of the two
(the table's "p-statistic" row tests that sum = 0).

Key published numbers to hit (target column → value):
- T4 c1 any 0.431 (0.023), HIV −0.055 (0.031); c2 amount 0.091 (0.012); c3 any 0.218,
  amount 0.274, amount² −0.063; c4 distance −0.076, distance² 0.010; c5 over −0.037 (0.023).
- T6 F-stats 74.98 and 193.29 (unclear which F — see open questions).
- T7 c2 Got −0.069 (0.062), Got×HIV 0.248 (0.169); c4 Got −0.303 (0.285), Got×HIV 1.689
  (0.784); p(sum=0) 0.30 and 0.07.

## 5. Robustness checks: what is feasible

| Check | In paper? | Feasible with our data? |
|---|---|---|
| Probit instead of OLS (Table 4 cols 6–10) | yes | yes (statsmodels), but not a course method |
| Exclude centers > 9 km | text only | **no** — already excluded; max distance 5.2 km |
| Exclude nurses who deviated | "not shown" | **no** — no nurse ID in data |
| VCT center (zone) fixed effects | "not shown" (fn. 10) | **yes** |
| Cluster by zone (16) instead of village | fn. 10 | **yes** (few clusters → wild bootstrap would be better) |
| Bivariate probit | Table 8 | possible but skip (not course) |
| Our own: .do spec vs published spec | — | **yes** |
| Our own: drop simaverage; drop covariates | — | **yes** (should barely change under randomization) |
| Our own: exactly-identified IV (Z = any) | — | **yes** — key re-analysis link |

## 6. Open questions (status after Steps 1–4; full results in [RESULTS_STEPS1-4.md](RESULTS_STEPS1-4.md))

Resolved:
- Q1: decision — published spec is primary, .do spec is robustness variant E (`05_robustness.py`).
- Q2: the F-stats are the village-clustered joint F-tests of all 20 excluded instruments (reproduced exactly: 74.98, 193.29).
- Q3: confirmed — amount² and distance/distance² are instruments; Tables 6–7 match exactly.
- Q4: yes — linearmodels `clustered, debiased=True` = pyfixest CRV1 = Stata; every SE matches.
- Q5: Table 1B n = 3,141 = everyone offered a test with non-missing covariates (raw data).
- Q6: Z predicts `hadsex12` missingness only borderline (joint p = 0.060).
- Q7: big deviation: planned vs actual zero vouchers 21%→17% (Mchinji), 21%→12% (Balaka), 50%→36% (Rumphi).
- New: `likenow` (Table 1B col 2) is not in the public data; approximated from `a8`.
- New: `simaverage` is constant within results zone in the IV sample → absorbed by zone FE.
- New: two Table 3 coefficients differ only in sign (probable manuscript typos).

Original questions:

1. **Which spec to replicate where .do ≠ paper?** Proposal: published spec as primary (it's
   what the report compares to); .do spec as a cross-check, both in `replication_check`.
2. **Table 6 F-statistics:** 74.98 / 193.29 — is this the joint F on all 20 excluded
   instruments with clustered SEs? Will check what reproduces it (and report honestly if
   nothing does).
3. **Amount² and distance² in Table 7:** paper's notes say they're instruments; confirm by
   matching coefficients.
4. Does pyfixest's CRV1 small-sample adjustment equal Stata's `cluster()` for `reg` and
   `ivreg`? (Expect yes for `reg`; verify for IV.)
5. The paper says 2,894 accepted a test of 3,185 offered (91%); Table 1B has n = 3,141 —
   check how the .do's sample for 1B is formed (probably `survey2004` respondents).
6. `hadsex12` is missing for 196 of 1,524 follow-up respondents (paper fn. 16: mostly
   unmarried adolescents who refused) — is missingness related to Z? (It's a baseline
   answer, given before the voucher draw, so it shouldn't be.)
7. Theoretical vs actual voucher distribution (nurse deviation) — how big is the "too few
   zeros" problem by site? Could it threaten the randomization assumption?
