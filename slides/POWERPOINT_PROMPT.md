# Prompt: build our STAT 156 presentation in PowerPoint

You are building a PowerPoint deck for a recorded 25–27 minute class presentation by two
students (Philip and Shourya). You have no other context about the project, so **everything
you need is in this prompt**, plus two things the user will attach:

1. `slides_wireframe_v2.pdf`: a picture of every slide (layout, content, figure placement).
   Match it closely, but make it look polished.
2. The image files listed below (from the folder `slides/assets/`).

## The project in three sentences
We replicated Thornton (2008, *American Economic Review*), a field experiment in Malawi that
randomly gave people cash vouchers ($0–$3) for collecting their HIV test result, and used the
vouchers as instruments to estimate whether learning your HIV status changes condom purchases.
Our replication matches the paper almost exactly. Our re-analysis with methods from the course
(stratified randomization tests, LATE, weak-instrument-robust confidence sets) finds the
demand result and the HIV-negative "no effect" result are robust, but the paper's headline
HIV-positive effect cannot be estimated reliably with the cleanest instrument.

## Hard rules
- **Do not change, round, or add any number.** Copy numbers, signs (− is a minus sign), and
  symbols exactly as written below. If something doesn't fit, shorten words, never numbers.
- **Do not write a script.** Speaker notes contain only the presenter/time line and the
  "be able to explain" reminder given below. The students present in their own words.
- 21 slides, in the order below. Don't add or drop slides.
- Leave the bracketed placeholder on slide 20 exactly as is; the students fill it in.

## Design
- 16:9, white background; slide 1 (title) dark background (#1C1C1C) with white text.
- One clean sans-serif font throughout (e.g. Aptos or Helvetica Neue).
  Title 32–36 pt bold; headline 18–22 pt semibold; body 16–20 pt; never below 14 pt
  except the source line (10–11 pt, gray).
- Under each title, the **headline** sentence with a thin vertical accent bar on its left.
- Colors: text #1F1F1F; accent blue #257DE0 (headline bar, big numbers); orange #F47230
  only for a single highlight; gray #8A8A8A for source lines. These match the figures.
- Layout: text (bullets/table) on the left ~45%, image on the right ~55%, as in the
  wireframe. Slides 3, 4, 10 and 11 have wide images: put the bullets on top (two short
  columns are fine) and the image full width below. Slides without an image use the full
  width for the table.
- Tables: native PowerPoint tables, no fill colors, a bold header row with a dark rule under
  it, thin light-gray row lines, left-aligned text.
- Max 4–5 bullets per slide, no sub-bullets. No clip art, no animations, no transitions.
- Images: insert as given; don't crop, recolor, or stretch them (keep the aspect ratio).
- Small slide number bottom-right on every slide except the title.

## Images to insert
| File | Slide |
|---|---|
| s03_timeline.png | 3 |
| s04_funnel.png | 4 |
| s05_dag.png | 5 |
| s08_fig3_attendance_by_incentive.png | 8 |
| s09_fig5_condoms_by_learning_and_hiv.png | 9 |
| s10_fig_robustness.png | 10 |
| s11_fig2_voucher_distribution.png | 11 |
| s13_fig_itt_by_district.png | 13 |
| s15_compliance.png | 15 |
| s16_fig_far_hivpos.png | 16 |
| s18_fig_exclusion_sensitivity.png | 18 |

If an image file is missing, put a gray placeholder box with its file name and continue.

## Slide-by-slide content

_Timing plan: 26.5 min total. Philip 13 min, Shourya 11.5 min, both together 2 min._

### Slide 1: Do cash incentives to learn your HIV status change behavior?
- **Presenter / time:** Both, 0.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Replication and re-analysis of Thornton (2008), American Economic Review
- **Bullets:**
  - Philip Chiu · Shourya Goyal
  - STAT 156: Causal Inference · UC Berkeley · Fall 2026
- **Speaker notes:** "Both · 0.5 min. Be able to explain: Both say hello on camera. One sentence each on who presents which half."

### Slide 2: The question
- **Presenter / time:** Philip, 1 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Does learning your HIV status change your behavior?
- **Bullets:**
  - HIV testing was promoted as prevention in the 2000s
  - Q1: how price-sensitive is demand for learning your result?
  - Q2: does learning it change condom purchases?
  - People who choose to learn differ from those who don't → need randomization
- **Speaker notes:** "Philip · 1 min. Be able to explain: Why a simple comparison of learners and non-learners would be biased."

### Slide 3: The experiment
- **Presenter / time:** Philip, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Two things were randomized: a cash voucher and the distance to the results center.
- **Bullets:**
  - Rural Malawi, 2004: free door-to-door HIV test
  - Voucher of $0–$3, paid only if you collect your result
  - Results tents placed at random locations
  - ~2 months later: condoms for sale, payable only from the ~30¢ given at the interview
- **Image (full width, below the bullets):** `s03_timeline.png`
- **Source line (small, bottom-left):** Source: Thornton (2008), Sections I–II
- **Speaker notes:** "Philip · 1.5 min. Be able to explain: Why the 30¢ rule matters: voucher money can't be what buys the condoms."

### Slide 4: Data and notation
- **Presenter / time:** Philip, 1 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** We rebuilt every sample from the public AEA package, and the counts match the paper.
- **Bullets:**
  - Z = any voucher · D = learned result · Y = bought condoms / number bought
  - Only 52 HIV+ people in the condom analysis
  - 34% learn without a voucher; 69% overall
- **Image (full width, below the bullets):** `s04_funnel.png`
- **Source line (small, bottom-left):** Source: Our replication of the paper's samples (code/01_clean.py)
- **Speaker notes:** "Philip · 1 min. Be able to explain: Why the sample shrinks at each step (Mchinji had no follow-up; only sexually active people)."

### Slide 5: Why instrumental variables
- **Presenter / time:** Philip, 1 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Learning is a choice, so we use the random voucher to move it.
- **Bullets:**
  - Naive comparison E[Y | D=1] − E[Y | D=0] is confounded by U
  - Voucher shifts D, and should affect Y only through D
  - An encouragement design (Ding Ch. 21)
  - Paper: 20 instruments (voucher and distance terms, with interactions)
- **Image (right side):** `s05_dag.png`
- **Speaker notes:** "Philip · 1 min. Be able to explain: What makes Z a valid instrument, in one sentence."

### Slide 6: Five assumptions
- **Presenter / time:** Philip, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** The IV estimate is the effect for compliers only if these hold.
- **Table (build as a native PowerPoint table):**

  | Assumption | In math | How it could fail here |
  |---|---|---|
  | Randomization | Z ⫫ {D(z), Y(z,d)} | district | Lottery deviated; redraws could depend on the person |
  | Relevance | E[D(1) − D(0)] ≠ 0 | Strong overall, weak for the 52 HIV+ people |
  | Exclusion | Y(1,d) = Y(0,d) | Voucher cash changes behavior directly |
  | Monotonicity | D(1) ≥ D(0) | A voucher stops someone learning (implausible) |
  | SUTVA | Yᵢ depends only on Zᵢ | Spouses / neighbors share vouchers or news |

- **Bullets:**
  - Then LATE = ITT on Y ÷ ITT on D (Ding Thm 21.1)
- **Speaker notes:** "Philip · 1.5 min. Be able to explain: Each assumption in plain words; which one you think is weakest and why."

### Slide 7: Replication scorecard
- **Presenter / time:** Philip, 1 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** We reproduce the paper essentially exactly.
- **Bullets:**
  - 481 of 489 published numbers match at printed precision
  - 6 “close”: one belief variable is not in the public data, plus rounding
  - 2 differ only in sign: probable typos in Table 3
  - First-stage F = 74.98 and 193.29 reproduced exactly
- **Big number (right side, large, accent color):** 481 / 489
- **Source line (small, bottom-left):** Source: output/tables/replication_check.csv
- **Speaker notes:** "Philip · 1 min. Be able to explain: What 'match' means (same number at the printed number of decimals)."

### Slide 8: Result 1: vouchers double demand
- **Presenter / time:** Philip, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Any voucher raises learning by 43 points: 34% learn without one, 79% with one.
- **Bullets:**
  - Table 4: 0.431 (SE 0.023), replicated
  - Each extra dollar helps, with diminishing returns
  - Distance: −7.6 points per km
  - HIV+ people 5.5 points less likely to collect
- **Image (right side):** `s08_fig3_attendance_by_incentive.png`
- **Source line (small, bottom-left):** Source: Paper Table 4, replicated
- **Speaker notes:** "Philip · 1.5 min. Be able to explain: Why even a tiny voucher has a big effect (the jump from $0 to $0.10)."

### Slide 9: Result 2: learning your status and condoms
- **Presenter / time:** Shourya, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** HIV+ people who learn buy about 1.4 more condoms (p = 0.07); HIV− people don't change.
- **Table (build as a native PowerPoint table):**

  | IV, paper's Table 7 | Bought any | Number bought |
  |---|---|---|
  | HIV− | −0.069 (0.062) | −0.30 (0.29) |
  | HIV+ | 0.18 (0.17), p = 0.30 | 1.39 (0.75), p = 0.07 |

- **Bullets:**
  - HIV+ effect = Got + Got×HIV = −0.30 + 1.69
  - The printed 1.689 is the HIV+ minus HIV− difference, not the HIV+ effect
- **Image (right side):** `s09_fig5_condoms_by_learning_and_hiv.png`
- **Source line (small, bottom-left):** Source: Paper Table 7, replicated; p-values ours (t with 56 df)
- **Speaker notes:** "Shourya · 1.5 min. Be able to explain: Why 1.689 is not the HIV+ effect; what p = 0.07 means with only 52 HIV+ people."

### Slide 10: Our robustness checks
- **Presenter / time:** Shourya, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Result 1 never moves; the HIV+ effect stays near 1.4, but its p-value ranges from 0.03 to 0.12.
- **Bullets:**
  - Zone fixed effects · cluster by zone · no covariates
  - The author's own .do-file specification
  - Drop one district at a time
  - Voucher effect (Table 4 col 3): 0.20–0.24 in every variant
- **Image (full width, below the bullets):** `s10_fig_robustness.png`
- **Source line (small, bottom-left):** Source: code/05_robustness.py
- **Speaker notes:** "Shourya · 1.5 min. Be able to explain: What each variant changes, and why a p-value that crosses 0.05 is fragile."

### Slide 11: Appraising the assumptions
- **Presenter / time:** Shourya, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Mostly credible, but three issues the paper underplays.
- **Bullets:**
  - Lottery not followed: far fewer $0 vouchers than planned (Rumphi 50% → 36%); nurse IDs aren't public, so we can't check it
  - Vouchers raise re-interview by 12 points; the paper's attrition table hides this by controlling for D
  - Vouchered people are 2.0 years older (p ≈ 0.04; the paper prints ***)
- **Image (full width, below the bullets):** `s11_fig2_voucher_distribution.png`
- **Source line (small, bottom-left):** Source: code/06_assumption_checks.py
- **Speaker notes:** "Shourya · 1.5 min. Be able to explain: Why controlling for D (a result of the voucher) is a 'bad control'."

### Slide 12: Re-analysis: analyze it as designed
- **Presenter / time:** Shourya, 1 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** One binary instrument, stratified by district, with design-based inference.
- **Table (build as a native PowerPoint table):**

  | Question | Course method | Ding |
  |---|---|---|
  | Did the voucher work? | Stratified Neyman + Fisher randomization test | Ch. 3–5 |
  | Can covariates sharpen it? | Lin's estimator | Ch. 6 |
  | Whom does it move? | Compliance types | Ch. 21–22 |
  | Effect of learning? | Wald / LATE | Thm 21.1 |
  | Is the instrument too weak? | Fieller–Anderson–Rubin set | §21.4.2 |
  | Do the assumptions hold? | IV inequalities; sensitivity; Lee bounds | Thm 22.2; Ch. 26 |

- **Bullets:**
  - Z = any voucher; strata = district (83% / 88% / 64% vouchered)
- **Speaker notes:** "Shourya · 1 min. Be able to explain: Why district is a stratum: the chance of a voucher differs by district."

### Slide 13: Stratification matters
- **Presenter / time:** Shourya, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Pooled, the voucher seems to raise condom buying; within each district it doesn't.
- **Bullets:**
  - Pooled: +0.072 (0.032)
  - Stratified by district: −0.024 (0.040)
  - Balaka has more vouchers (88%) and more condom buying (40%) than Rumphi (64%, 10%)
  - Simpson's paradox: district confounds the pooled comparison
- **Image (right side):** `s13_fig_itt_by_district.png`
- **Source line (small, bottom-left):** Source: code/07_reanalysis_experiment.py
- **Speaker notes:** "Shourya · 1.5 min. Be able to explain: Explain Simpson's paradox with these two districts."

### Slide 14: Intention-to-treat effects
- **Presenter / time:** Shourya, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Randomization tests confirm the demand result and reject nothing for HIV+ people.
- **Table (build as a native PowerPoint table):**

  | Effect of Z | Estimate (SE) | FRT p |
  |---|---|---|
  | Z → D (all) | 0.440 (0.022) | < 0.0001 |
  | HIV−, bought any | −0.033 (0.040) | 0.40 |
  | HIV+, bought any | 0.336 (0.094)* | 0.38 |
  | HIV+, number bought | 1.407 (0.453)* | 0.16–0.26 |

- **Bullets:**
  - *SE unreliable: only 10 HIV+ people drew no voucher
  - Normal approximation says t ≈ 3.6 and 3.1; the exact test says no
- **Source line (small, bottom-left):** Source: code/07_reanalysis_experiment.py; 10,000 within-district draws
- **Speaker notes:** "Shourya · 1.5 min. Be able to explain: What the FRT's sharp null says, and why it is trustworthy with 10 controls."

### Slide 15: Compliers and the LATE
- **Presenter / time:** Philip, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** The HIV− LATE is near zero and precise; the HIV+ LATE is not usable.
- **Bullets:**
  - HIV−: 44% compliers, 38% always-takers, 18% never-takers
  - HIV− LATE (bought any): −0.076, 95% CI [−0.25, 0.10]; paper −0.069
  - HIV+ first stage: 0.31 (SE 0.37), t² = 0.7
  - HIV+ “LATE” = 1.09 on a probability: impossible
- **Image (right side):** `s15_compliance.png`
- **Source line (small, bottom-left):** Source: code/08_reanalysis_iv.py
- **Speaker notes:** "Philip · 1.5 min. Be able to explain: Who the compliers are in this study, and why a weak first stage gives absurd LATEs."

### Slide 16: Weak instrument: the FAR set is unbounded
- **Presenter / time:** Philip, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** For HIV+ people, the data rule out no effect size.
- **Bullets:**
  - For each candidate effect b, test whether Z affects Y − bD (Ding §21.4.2)
  - 95% set = every b that is not rejected
  - HIV−: [−0.25, 0.10], the same as the usual CI
  - HIV+: no b is rejected → unbounded
- **Image (right side):** `s16_fig_far_hivpos.png`
- **Source line (small, bottom-left):** Source: code/08_reanalysis_iv.py
- **Speaker notes:** "Philip · 1.5 min. Be able to explain: Why a weak instrument makes the confidence set infinite."

### Slide 17: Why the paper finds an effect
- **Presenter / time:** Philip, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** The HIV+ estimate needs the voucher and distance instruments together.
- **Table (build as a native PowerPoint table):**

  | Instruments | HIV+ effect (number) | p | F for D×HIV |
  |---|---|---|---|
  | Paper: all 20 | 1.39 | 0.07 | 193 |
  | Z, Z×HIV only | 1.54 | 0.20 | 3.3 |
  | Voucher terms only (12) | 0.71 | 0.38 | 6.8 |
  | Distance terms only (8) | 3.97 | 0.24 | 0.6 |

- **Bullets:**
  - F = 193 is mostly mechanical: D×HIV = 0 whenever HIV = 0
  - Different instruments move different compliers
- **Source line (small, bottom-left):** Source: code/08_reanalysis_iv.py (paper's controls, village-clustered)
- **Speaker notes:** "Philip · 1.5 min. Be able to explain: Why the paper's F = 193 overstates instrument strength for HIV+ people."

### Slide 18: Stress-testing the assumptions
- **Presenter / time:** Shourya, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Neither attrition nor a plausible exclusion violation overturns the HIV− null.
- **Bullets:**
  - IV inequalities hold for HIV−; one borderline for HIV+ (p = 0.08)
  - Exclusion: the voucher would have to cut condom buying directly by more than 6 points to hide a positive HIV− effect; unlikely given the 30¢ rule
  - Attrition: Lee bounds for HIV− (bought any) are [−0.15, 0.03] and still include 0
- **Image (right side):** `s18_fig_exclusion_sensitivity.png`
- **Source line (small, bottom-left):** Source: code/08_reanalysis_iv.py, code/09_sensitivity.py
- **Speaker notes:** "Shourya · 1.5 min. Be able to explain: What Lee bounds assume (a voucher never makes someone less likely to be re-interviewed)."

### Slide 19: Paper vs our re-analysis
- **Presenter / time:** Shourya, 1.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** We agree on demand and on HIV− people; we differ on HIV+ people and on attrition.
- **Table (build as a native PowerPoint table):**

  | Question | Paper | Ours | Agree? |
  |---|---|---|---|
  | Voucher → learn | 0.431 | 0.440 | Yes |
  | HIV− effect (bought any) | −0.069 | −0.076, CI [−0.25, 0.10] | Yes |
  | HIV+ effect (number) | 1.39 (p = 0.07) | Not identified with one voucher; FAR unbounded | No |
  | Voucher → re-interview | No effect (controls for D) | +12 points (p < 0.001) | No |

- **Bullets:**
  - Why: the paper's precision comes from combining 20 voucher and distance instruments
- **Speaker notes:** "Shourya · 1.5 min. Be able to explain: For each 'No', the reason in one sentence."

### Slide 20: Takeaways
- **Presenter / time:** Both, 1 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Demand is price-sensitive; the HIV+ behavior effect is too uncertain to call.
- **Bullets:**
  - Demand for learning HIV status is very price-sensitive (robust)
  - Learning an HIV− result: no change in condom buying (robust)
  - Learning an HIV+ result: suggestive, but 52 people are too few
  - [Our own one-line lesson about causal inference: write this yourselves]
- **Big number (right side, large, accent color):** 0.44  ·  ≈0  ·  ?
- **Speaker notes:** "Both · 1 min. Be able to explain: Each of you gives one takeaway in your own words."

### Slide 21: References and code
- **Presenter / time:** Both, 0.5 min (put this in the speaker notes, not on the slide)
- **Headline (one-sentence message under the title):** Everything is reproducible from one command.
- **Bullets:**
  - Thornton (2008), AER 98(5): 1829–1863
  - Ding (2024), A First Course in Causal Inference
  - Imbens & Angrist (1994); Angrist, Imbens & Rubin (1996); Lin (2013); Lee (2009); Balke & Pearl (1997)
  - Code: github.com/shourya-g/156_final_project  (./run_all.sh)
- **Speaker notes:** "Both · 0.5 min. Be able to explain: Can be shown silently while saying thank you."

## When you are done
Check every slide against this list: same 21 titles in order, every number identical, every
image on the right slide, speaker notes contain the presenter/time line, nothing overflows
its box, and no text is smaller than 14 pt (except source lines). Then save as
`thornton_presentation.pptx`.
