"""
build_slides.py — one source of truth for the video slides.

What:  From the SLIDES list below, writes
         slides/slides_wireframe_v2.pdf   (a picture of every slide, with the real figures)
         slides/POWERPOINT_PROMPT.md      (self-contained instructions for an AI agent that
                                           builds the .pptx; it has no other project context)
       and copies every figure a slide needs into slides/assets/ with a slide-numbered name.
Why:   the slide text and the prompt must say the same thing, and every number must come from
       output/tables/ (checked by hand against those CSVs on 2026-12-14).
Run:   .venv/bin/python slides/make_diagrams.py && .venv/bin/python slides/build_slides.py
       (needs Google Chrome for the PDF; run ./run_all.sh first so the figures exist)
"""
import html
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLIDES_DIR = ROOT / "slides"
ASSETS = SLIDES_DIR / "assets"
FIGS = ROOT / "output" / "figures"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# figure in output/figures  ->  name in slides/assets
COPY = {
    "fig3_attendance_by_incentive.png": "s08_fig3_attendance_by_incentive.png",
    "fig5_condoms_by_learning_and_hiv.png": "s09_fig5_condoms_by_learning_and_hiv.png",
    "fig_robustness.png": "s10_fig_robustness.png",
    "fig2_voucher_distribution.png": "s11_fig2_voucher_distribution.png",
    "fig_itt_by_district.png": "s13_fig_itt_by_district.png",
    "fig_far_hivpos.png": "s16_fig_far_hivpos.png",
    "fig_exclusion_sensitivity.png": "s18_fig_exclusion_sensitivity.png",
}

P, S, B = "Philip", "Shourya", "Both"

# Each slide: n, who, min, title, headline (the one-sentence message), bullets, table
# (header row + rows) or None, image (file in assets) or None, note (what to be able to
# explain; NOT a script), source.
SLIDES = [
    dict(n=1, who=B, min=0.5, title="Do cash incentives to learn your HIV status change behavior?",
         headline="Replication and re-analysis of Thornton (2008), American Economic Review",
         bullets=["Philip Chiu · Shourya Goyal", "STAT 156: Causal Inference · UC Berkeley · Fall 2026"],
         note="Both say hello on camera. One sentence each on who presents which half.", kind="title"),
    dict(n=2, who=P, min=1, title="The question",
         headline="Does learning your HIV status change your behavior?",
         bullets=["HIV testing was promoted as prevention in the 2000s",
                  "Q1: how price-sensitive is demand for learning your result?",
                  "Q2: does learning it change condom purchases?",
                  "People who choose to learn differ from those who don't → need randomization"],
         note="Why a simple comparison of learners and non-learners would be biased."),
    dict(n=3, who=P, min=1.5, title="The experiment",
         headline="Two things were randomized: a cash voucher and the distance to the results center.",
         bullets=["Rural Malawi, 2004: free door-to-door HIV test",
                  "Voucher of $0–$3, paid only if you collect your result",
                  "Results tents placed at random locations",
                  "~2 months later: condoms for sale, payable only from the ~30¢ given at the interview"],
         image="s03_timeline.png", wide=True,
         note="Why the 30¢ rule matters: voucher money can't be what buys the condoms.",
         source="Thornton (2008), Sections I–II"),
    dict(n=4, who=P, min=1, title="Data and notation",
         headline="We rebuilt every sample from the public AEA package, and the counts match the paper.",
         bullets=["Z = any voucher · D = learned result · Y = bought condoms / number bought",
                  "Only 52 HIV+ people in the condom analysis",
                  "34% learn without a voucher; 69% overall"],
         image="s04_funnel.png", wide=True,
         note="Why the sample shrinks at each step (Mchinji had no follow-up; only sexually active people).",
         source="Our replication of the paper's samples (code/01_clean.py)"),
    dict(n=5, who=P, min=1, title="Why instrumental variables",
         headline="Learning is a choice, so we use the random voucher to move it.",
         bullets=["Naive comparison E[Y | D=1] − E[Y | D=0] is confounded by U",
                  "Voucher shifts D, and should affect Y only through D",
                  "An encouragement design (Ding Ch. 21)",
                  "Paper: 20 instruments (voucher and distance terms, with interactions)"],
         image="s05_dag.png",
         note="What makes Z a valid instrument, in one sentence."),
    dict(n=6, who=P, min=1.5, title="Five assumptions",
         headline="The IV estimate is the effect for compliers only if these hold.",
         table=[["Assumption", "In math", "How it could fail here"],
                ["Randomization", "Z ⫫ {D(z), Y(z,d)} | district", "Lottery deviated; redraws could depend on the person"],
                ["Relevance", "E[D(1) − D(0)] ≠ 0", "Strong overall, weak for the 52 HIV+ people"],
                ["Exclusion", "Y(1,d) = Y(0,d)", "Voucher cash changes behavior directly"],
                ["Monotonicity", "D(1) ≥ D(0)", "A voucher stops someone learning (implausible)"],
                ["SUTVA", "Yᵢ depends only on Zᵢ", "Spouses / neighbors share vouchers or news"]],
         bullets=["Then LATE = ITT on Y ÷ ITT on D (Ding Thm 21.1)"],
         note="Each assumption in plain words; which one you think is weakest and why."),
    dict(n=7, who=P, min=1, title="Replication scorecard",
         headline="We reproduce the paper essentially exactly.",
         bullets=["481 of 489 published numbers match at printed precision",
                  "6 “close”: one belief variable is not in the public data, plus rounding",
                  "2 differ only in sign: probable typos in Table 3",
                  "First-stage F = 74.98 and 193.29 reproduced exactly"],
         bignum="481 / 489",
         note="What 'match' means (same number at the printed number of decimals).",
         source="output/tables/replication_check.csv"),
    dict(n=8, who=P, min=1.5, title="Result 1: vouchers double demand",
         headline="Any voucher raises learning by 43 points: 34% learn without one, 79% with one.",
         bullets=["Table 4: 0.431 (SE 0.023), replicated",
                  "Each extra dollar helps, with diminishing returns",
                  "Distance: −7.6 points per km",
                  "HIV+ people 5.5 points less likely to collect"],
         image="s08_fig3_attendance_by_incentive.png",
         note="Why even a tiny voucher has a big effect (the jump from $0 to $0.10).",
         source="Paper Table 4, replicated"),
    dict(n=9, who=S, min=1.5, title="Result 2: learning your status and condoms",
         headline="HIV+ people who learn buy about 1.4 more condoms (p = 0.07); HIV− people don't change.",
         table=[["IV, paper's Table 7", "Bought any", "Number bought"],
                ["HIV−", "−0.069 (0.062)", "−0.30 (0.29)"],
                ["HIV+", "0.18 (0.17), p = 0.30", "1.39 (0.75), p = 0.07"]],
         bullets=["HIV+ effect = Got + Got×HIV = −0.30 + 1.69",
                  "The printed 1.689 is the HIV+ minus HIV− difference, not the HIV+ effect"],
         image="s09_fig5_condoms_by_learning_and_hiv.png",
         note="Why 1.689 is not the HIV+ effect; what p = 0.07 means with only 52 HIV+ people.",
         source="Paper Table 7, replicated; p-values ours (t with 56 df)"),
    dict(n=10, who=S, min=1.5, title="Our robustness checks",
         headline="Result 1 never moves; the HIV+ effect stays near 1.4, but its p-value ranges from 0.03 to 0.12.",
         bullets=["Zone fixed effects · cluster by zone · no covariates",
                  "The author's own .do-file specification",
                  "Drop one district at a time",
                  "Voucher effect (Table 4 col 3): 0.20–0.24 in every variant"],
         image="s10_fig_robustness.png", wide=True,
         note="What each variant changes, and why a p-value that crosses 0.05 is fragile.",
         source="code/05_robustness.py"),
    dict(n=11, who=S, min=1.5, title="Appraising the assumptions",
         headline="Mostly credible, but three issues the paper underplays.",
         bullets=["Lottery not followed: far fewer $0 vouchers than planned (Rumphi 50% → 36%); nurse IDs aren't public, so we can't check it",
                  "Vouchers raise re-interview by 12 points; the paper's attrition table hides this by controlling for D",
                  "Vouchered people are 2.0 years older (p ≈ 0.04; the paper prints ***)"],
         image="s11_fig2_voucher_distribution.png", wide=True,
         note="Why controlling for D (a result of the voucher) is a 'bad control'.",
         source="code/06_assumption_checks.py"),
    dict(n=12, who=S, min=1, title="Re-analysis: analyze it as designed",
         headline="One binary instrument, stratified by district, with design-based inference.",
         table=[["Question", "Course method", "Ding"],
                ["Did the voucher work?", "Stratified Neyman + Fisher randomization test", "Ch. 3–5"],
                ["Can covariates sharpen it?", "Lin's estimator", "Ch. 6"],
                ["Whom does it move?", "Compliance types", "Ch. 21–22"],
                ["Effect of learning?", "Wald / LATE", "Thm 21.1"],
                ["Is the instrument too weak?", "Fieller–Anderson–Rubin set", "§21.4.2"],
                ["Do the assumptions hold?", "IV inequalities; sensitivity; Lee bounds", "Thm 22.2; Ch. 26"]],
         bullets=["Z = any voucher; strata = district (83% / 88% / 64% vouchered)"],
         note="Why district is a stratum: the chance of a voucher differs by district."),
    dict(n=13, who=S, min=1.5, title="Stratification matters",
         headline="Pooled, the voucher seems to raise condom buying; within each district it doesn't.",
         bullets=["Pooled: +0.072 (0.032)",
                  "Stratified by district: −0.024 (0.040)",
                  "Balaka has more vouchers (88%) and more condom buying (40%) than Rumphi (64%, 10%)",
                  "Simpson's paradox: district confounds the pooled comparison"],
         image="s13_fig_itt_by_district.png",
         note="Explain Simpson's paradox with these two districts.",
         source="code/07_reanalysis_experiment.py"),
    dict(n=14, who=S, min=1.5, title="Intention-to-treat effects",
         headline="Randomization tests confirm the demand result and reject nothing for HIV+ people.",
         table=[["Effect of Z", "Estimate (SE)", "FRT p"],
                ["Z → D (all)", "0.440 (0.022)", "< 0.0001"],
                ["HIV−, bought any", "−0.033 (0.040)", "0.40"],
                ["HIV+, bought any", "0.336 (0.094)*", "0.38"],
                ["HIV+, number bought", "1.407 (0.453)*", "0.16–0.26"]],
         bullets=["*SE unreliable: only 10 HIV+ people drew no voucher",
                  "Normal approximation says t ≈ 3.6 and 3.1; the exact test says no"],
         note="What the FRT's sharp null says, and why it is trustworthy with 10 controls.",
         source="code/07_reanalysis_experiment.py; 10,000 within-district draws"),
    dict(n=15, who=P, min=1.5, title="Compliers and the LATE",
         headline="The HIV− LATE is near zero and precise; the HIV+ LATE is not usable.",
         bullets=["HIV−: 44% compliers, 38% always-takers, 18% never-takers",
                  "HIV− LATE (bought any): −0.076, 95% CI [−0.25, 0.10]; paper −0.069",
                  "HIV+ first stage: 0.31 (SE 0.37), t² = 0.7",
                  "HIV+ “LATE” = 1.09 on a probability: impossible"],
         image="s15_compliance.png",
         note="Who the compliers are in this study, and why a weak first stage gives absurd LATEs.",
         source="code/08_reanalysis_iv.py"),
    dict(n=16, who=P, min=1.5, title="Weak instrument: the FAR set is unbounded",
         headline="For HIV+ people, the data rule out no effect size.",
         bullets=["For each candidate effect b, test whether Z affects Y − bD (Ding §21.4.2)",
                  "95% set = every b that is not rejected",
                  "HIV−: [−0.25, 0.10], the same as the usual CI",
                  "HIV+: no b is rejected → unbounded"],
         image="s16_fig_far_hivpos.png",
         note="Why a weak instrument makes the confidence set infinite.",
         source="code/08_reanalysis_iv.py"),
    dict(n=17, who=P, min=1.5, title="Why the paper finds an effect",
         headline="The HIV+ estimate needs the voucher and distance instruments together.",
         table=[["Instruments", "HIV+ effect (number)", "p", "F for D×HIV"],
                ["Paper: all 20", "1.39", "0.07", "193"],
                ["Z, Z×HIV only", "1.54", "0.20", "3.3"],
                ["Voucher terms only (12)", "0.71", "0.38", "6.8"],
                ["Distance terms only (8)", "3.97", "0.24", "0.6"]],
         bullets=["F = 193 is mostly mechanical: D×HIV = 0 whenever HIV = 0",
                  "Different instruments move different compliers"],
         note="Why the paper's F = 193 overstates instrument strength for HIV+ people.",
         source="code/08_reanalysis_iv.py (paper's controls, village-clustered)"),
    dict(n=18, who=S, min=1.5, title="Stress-testing the assumptions",
         headline="Neither attrition nor a plausible exclusion violation overturns the HIV− null.",
         bullets=["IV inequalities hold for HIV−; one borderline for HIV+ (p = 0.08)",
                  "Exclusion: the voucher would have to cut condom buying directly by more than 6 points to hide a positive HIV− effect; unlikely given the 30¢ rule",
                  "Attrition: Lee bounds for HIV− (bought any) are [−0.15, 0.03] and still include 0"],
         image="s18_fig_exclusion_sensitivity.png",
         note="What Lee bounds assume (a voucher never makes someone less likely to be re-interviewed).",
         source="code/08_reanalysis_iv.py, code/09_sensitivity.py"),
    dict(n=19, who=S, min=1.5, title="Paper vs our re-analysis",
         headline="We agree on demand and on HIV− people; we differ on HIV+ people and on attrition.",
         table=[["Question", "Paper", "Ours", "Agree?"],
                ["Voucher → learn", "0.431", "0.440", "Yes"],
                ["HIV− effect (bought any)", "−0.069", "−0.076, CI [−0.25, 0.10]", "Yes"],
                ["HIV+ effect (number)", "1.39 (p = 0.07)", "Not identified with one voucher; FAR unbounded", "No"],
                ["Voucher → re-interview", "No effect (controls for D)", "+12 points (p < 0.001)", "No"]],
         bullets=["Why: the paper's precision comes from combining 20 voucher and distance instruments"],
         note="For each 'No', the reason in one sentence."),
    dict(n=20, who=B, min=1, title="Takeaways",
         headline="Demand is price-sensitive; the HIV+ behavior effect is too uncertain to call.",
         bullets=["Demand for learning HIV status is very price-sensitive (robust)",
                  "Learning an HIV− result: no change in condom buying (robust)",
                  "Learning an HIV+ result: suggestive, but 52 people are too few",
                  "[Our own one-line lesson about causal inference: write this yourselves]"],
         bignum="0.44  ·  ≈0  ·  ?",
         note="Each of you gives one takeaway in your own words."),
    dict(n=21, who=B, min=0.5, title="References and code",
         headline="Everything is reproducible from one command.",
         bullets=["Thornton (2008), AER 98(5): 1829–1863",
                  "Ding (2024), A First Course in Causal Inference",
                  "Imbens & Angrist (1994); Angrist, Imbens & Rubin (1996); Lin (2013); Lee (2009); Balke & Pearl (1997)",
                  "Code: github.com/shourya-g/156_final_project  (./run_all.sh)"],
         note="Can be shown silently while saying thank you."),
]


# ---------------------------------------------------------------- helpers
def e(s):
    return html.escape(s)


def table_html(rows):
    head = "".join(f"<th>{e(c)}</th>" for c in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


CSS = """
@page { size: 13.333in 7.5in; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: -apple-system, 'Helvetica Neue', Arial, sans-serif; color: #1f1f1f; }
.slide { width: 13.333in; height: 7.5in; padding: 0.5in 0.65in 0.4in; position: relative;
         page-break-after: always; background: #fff; overflow: hidden; }
.meta { font-size: 11pt; letter-spacing: .08em; color: #8a8a8a; text-transform: uppercase; }
.meta b { color: #257de0; }
h1 { font-size: 32pt; margin: .1in 0 .12in; font-weight: 700; }
.head { font-size: 18pt; font-weight: 600; border-left: 5px solid #257de0; padding-left: .15in; margin-bottom: .22in; }
.cols { display: flex; gap: .35in; align-items: flex-start; }
.left { flex: 1 1 46%; } .right { flex: 1 1 54%; text-align: center; }
.full { width: 100%; }
.wide img { display: block; margin: .12in auto 0; max-height: 2.9in; }
.wide ul { columns: 2; column-gap: .4in; }
ul { margin: 0; padding-left: .25in; font-size: 15.5pt; line-height: 1.38; }
li { margin-bottom: .07in; }
img { max-width: 100%; max-height: 4.3in; }
table { border-collapse: collapse; font-size: 13.5pt; margin-bottom: .15in; width: 100%; }
th { text-align: left; border-bottom: 2px solid #1f1f1f; padding: 5px 8px; }
td { border-bottom: 1px solid #ddd; padding: 5px 8px; vertical-align: top; }
.big { font-size: 66pt; font-weight: 700; color: #257de0; margin-top: .6in; }
.note { position: absolute; left: .65in; right: .65in; bottom: .38in; font-size: 10.5pt;
        color: #555; background: #f4f6f9; border-radius: 6px; padding: 6px 10px; }
.src { position: absolute; left: .65in; bottom: .08in; font-size: 9.5pt; color: #8a8a8a; }
.title-slide { background: #1c1c1c; color: #fff; }
.title-slide h1 { font-size: 40pt; margin-top: 1.6in; }
.title-slide .head { border-color: #f47230; color: #ddd; font-weight: 400; }
.title-slide ul { list-style: none; padding: 0; color: #fff; }
.title-slide .note { background: #2a2a2a; color: #bbb; }
"""


def slide_html(s):
    meta = f"<div class='meta'><b>{e(s['who'])}</b> · {s['min']:g} min · slide {s['n']}</div>"
    head = f"<h1>{e(s['title'])}</h1><div class='head'>{e(s['headline'])}</div>"
    bullets = "<ul>" + "".join(f"<li>{e(b)}</li>" for b in s.get("bullets", [])) + "</ul>"
    tab = table_html(s["table"]) if s.get("table") else ""
    note = f"<div class='note'><b>Be able to explain (own words):</b> {e(s['note'])}</div>"
    src = f"<div class='src'>Source: {e(s['source'])}</div>" if s.get("source") else ""
    if s.get("kind") == "title":
        return f"<section class='slide title-slide'>{meta}{head}{bullets}{note}</section>"
    visual = ""
    if s.get("image"):
        visual = f"<img src='assets/{s['image']}'>"
    elif s.get("bignum"):
        visual = f"<div class='big'>{e(s['bignum'])}</div>"
    if s.get("wide"):
        body = f"<div class='full wide'>{tab}{bullets}{visual}</div>"
    elif visual:
        body = f"<div class='cols'><div class='left'>{tab}{bullets}</div><div class='right'>{visual}</div></div>"
    else:
        body = f"<div class='full'>{tab}{bullets}</div>"
    return f"<section class='slide'>{meta}{head}{body}{note}{src}</section>"


def build_pdf():
    page = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
    page += "".join(slide_html(s) for s in SLIDES) + "</body></html>"
    html_path = SLIDES_DIR / "slides_wireframe_v2.html"
    html_path.write_text(page, encoding="utf-8")
    pdf = SLIDES_DIR / "slides_wireframe_v2.pdf"
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", html_path.as_uri()],
                   check=True, capture_output=True)
    html_path.unlink()
    print("wrote", pdf)


def slide_md(s):
    out = [f"### Slide {s['n']}: {s['title']}",
           f"- **Presenter / time:** {s['who']}, {s['min']:g} min (put this in the speaker notes, not on the slide)",
           f"- **Headline (one-sentence message under the title):** {s['headline']}"]
    if s.get("table"):
        t = s["table"]
        out.append("- **Table (build as a native PowerPoint table):**\n")
        out.append("  | " + " | ".join(t[0]) + " |")
        out.append("  |" + "---|" * len(t[0]))
        out += ["  | " + " | ".join(r) + " |" for r in t[1:]]
        out.append("")
    if s.get("bullets"):
        out.append("- **Bullets:**")
        out += [f"  - {b}" for b in s["bullets"]]
    if s.get("image"):
        where = "full width, below the bullets" if s.get("wide") else "right side"
        out.append(f"- **Image ({where}):** `{s['image']}`")
    if s.get("bignum"):
        out.append(f"- **Big number (right side, large, accent color):** {s['bignum']}")
    if s.get("source"):
        out.append(f"- **Source line (small, bottom-left):** Source: {s['source']}")
    out.append(f"- **Speaker notes:** \"{s['who']} · {s['min']:g} min. Be able to explain: {s['note']}\"")
    return "\n".join(out)


PROMPT_HEAD = """# Prompt: build our STAT 156 presentation in PowerPoint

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
"""

PROMPT_TAIL = """
## When you are done
Check every slide against this list: same 21 titles in order, every number identical, every
image on the right slide, speaker notes contain the presenter/time line, nothing overflows
its box, and no text is smaller than 14 pt (except source lines). Then save as
`thornton_presentation.pptx`.
"""


def build_prompt():
    total = sum(s["min"] for s in SLIDES)
    by = {w: sum(s["min"] for s in SLIDES if s["who"] == w) for w in (P, S, B)}
    timing = (f"\n_Timing plan: {total:g} min total. Philip {by[P]:g} min, Shourya {by[S]:g} min, "
              f"both together {by[B]:g} min._\n\n")
    text = PROMPT_HEAD + timing + "\n\n".join(slide_md(s) for s in SLIDES) + "\n" + PROMPT_TAIL
    (SLIDES_DIR / "POWERPOINT_PROMPT.md").write_text(text, encoding="utf-8")
    print("wrote", SLIDES_DIR / "POWERPOINT_PROMPT.md", "|", timing.strip())


def copy_assets():
    ASSETS.mkdir(exist_ok=True)
    for src, dst in COPY.items():
        shutil.copy(FIGS / src, ASSETS / dst)
    needed = {s["image"] for s in SLIDES if s.get("image")}
    missing = [f for f in needed if not (ASSETS / f).exists()]
    assert not missing, f"missing assets (run make_diagrams.py): {missing}"


if __name__ == "__main__":
    copy_assets()
    build_prompt()
    build_pdf()
