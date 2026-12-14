"""
make_diagrams.py — the four slide diagrams that are not result figures.

What:  s03_timeline.png  (how the experiment worked, step by step)
       s04_funnel.png    (sample sizes, main sample -> 52 HIV+ people)
       s05_dag.png       (Z -> D -> Y with an unobserved confounder U)
       s15_compliance.png (shares of compliers / always-takers / never-takers)
Why:   the slides need simple pictures for the design and the IV logic. The numbers are read
       from output/tables/ (never typed in), so run ./run_all.sh first.
Out:   slides/assets/*.png
Run:   .venv/bin/python slides/make_diagrams.py
Textbook: encouragement design and IV, Ding Ch 21 (PDF p.307+); compliance types, Thm 22.1 (p.328).
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
from utils import BLUE, GRAY, INK, ORANGE, ROOT, TABLES, load_clean, set_plot_style  # noqa: E402

ASSETS = ROOT / "slides" / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)
set_plot_style()
plt.rcParams.update({"font.size": 15, "axes.grid": False})


def save(fig, name):
    fig.savefig(ASSETS / f"{name}.png", dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", ASSETS / f"{name}.png")


def box(ax, x, y, w, h, title, body, color):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                fc="white", ec=color, lw=2.5))
    ax.text(x + w / 2, y + h - 0.13, title, ha="center", va="top", fontsize=15,
            fontweight="bold", color=INK)
    ax.text(x + w / 2, y + h / 2 - 0.12, body, ha="center", va="center", fontsize=12.5,
            color=INK, linespacing=1.4)


def arrow(ax, p, q, color=INK, style="-|>", ls="-", lw=2.2, rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=22, color=color,
                                 lw=lw, linestyle=ls, connectionstyle=f"arc3,rad={rad}"))


# ---------------------------------------------------------------- 1. timeline
def timeline():
    d = load_clean("main")
    n_main = len(d)
    fig, ax = plt.subplots(figsize=(13, 3.6))
    ax.set_xlim(0, 13); ax.set_ylim(0, 3.6); ax.axis("off")
    steps = [
        ("1. Baseline (2004)", f"Door-to-door\nHIV test\n(n = {n_main:,})", GRAY, None),
        ("2. Voucher lottery", "Draw \\$0 to \\$3, paid\nonly if the result\nis collected", BLUE, "random  →  Z"),
        ("3. Results center", "Tent at a random\nspot; learn your\nresult or not", BLUE, "random distance  →  D"),
        ("4. Follow-up", "~2 months later:\ngiven ~30¢, may buy\ncondoms only with it", ORANGE, "outcome  →  Y"),
    ]
    w, h, gap = 2.85, 2.3, 0.45
    for i, (t, b, c, tag) in enumerate(steps):
        x = 0.15 + i * (w + gap)
        box(ax, x, 0.35, w, h, t, b, c)
        if tag:
            ax.text(x + w / 2, 2.95, tag, ha="center", va="center", fontsize=13,
                    fontweight="bold", color=c)
        if i < 3:
            arrow(ax, (x + w + 0.03, 1.5), (x + w + gap - 0.03, 1.5))
    save(fig, "s03_timeline")


# ---------------------------------------------------------------- 2. sample funnel
def funnel():
    main = load_clean("main")
    fu = load_clean("followup")
    iv = load_clean("iv")
    rows = [
        ("Main sample (tested, 119 villages)", len(main)),
        ("Eligible for follow-up (Balaka, Rumphi)", int(main["eligible_followup"].sum())),
        ("Re-interviewed at follow-up", len(fu)),
        ("Sexually active in 2004 = IV sample", len(iv)),
        ("... of whom HIV-positive", int(iv["hiv2004"].sum())),
    ]
    fig, ax = plt.subplots(figsize=(11, 4.2))
    labels = [r[0] for r in rows][::-1]
    vals = [r[1] for r in rows][::-1]
    colors = [ORANGE] + [BLUE] * (len(rows) - 1)
    bars = ax.barh(labels, vals, color=colors, height=0.62, edgecolor="white", linewidth=2)
    for b, v in zip(bars, vals):
        ax.text(b.get_width() + 40, b.get_y() + b.get_height() / 2, f"{v:,}",
                va="center", fontsize=15, fontweight="bold", color=INK)
    ax.set_xlim(0, max(vals) * 1.15)
    ax.set_xticks([]); ax.spines[["left", "bottom"]].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=14)
    save(fig, "s04_funnel")


# ---------------------------------------------------------------- 3. DAG
def dag():
    fig, ax = plt.subplots(figsize=(10, 4.6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 4.6); ax.axis("off")
    nodes = {"Z": (1.3, 1.4), "D": (5, 1.4), "Y": (8.7, 1.4), "U": (6.85, 3.75)}
    desc = {"Z": "voucher\n(randomized)", "D": "learned\nHIV result", "Y": "condoms\nbought",
            "U": "unobserved\n(e.g. caution)"}
    col = {"Z": BLUE, "D": INK, "Y": ORANGE, "U": GRAY}
    for k, (x, y) in nodes.items():
        ax.add_patch(plt.Circle((x, y), 0.55, fc="white", ec=col[k], lw=3,
                                ls="--" if k == "U" else "-"))
        ax.text(x, y, k, ha="center", va="center", fontsize=24, fontweight="bold", color=col[k])
        dy = -1.05 if k != "U" else 0
        dx = 0 if k != "U" else 1.6
        ax.text(x + dx, y + dy, desc[k], ha="center", va="center", fontsize=13, color=INK)
    r = 0.6
    arrow(ax, (1.3 + r, 1.4), (5 - r, 1.4), lw=3)
    arrow(ax, (5 + r, 1.4), (8.7 - r, 1.4), lw=3)
    arrow(ax, (6.85 - 0.4, 3.75 - 0.4), (5 + 0.35, 1.4 + 0.47), color=GRAY, ls="--")
    arrow(ax, (6.85 + 0.4, 3.75 - 0.4), (8.7 - 0.35, 1.4 + 0.47), color=GRAY, ls="--")
    # exclusion restriction: there is no arrow straight from Z to Y
    ax.text(5, -0.55, "No arrow from Z straight to Y: the exclusion restriction", ha="center",
            fontsize=13, color=INK, style="italic")
    ax.set_ylim(-0.9, 4.6)
    save(fig, "s05_dag")


# ---------------------------------------------------------------- 4. compliance shares
def compliance():
    c = pd.read_csv(TABLES / "reanalysis_compliers.csv")
    c = c.set_index("group").loc[["HIV-positive", "HIV-negative", "All (n=1,008)"]]
    labels = ["HIV+ (52)", "HIV− (956)", "All (1,008)"]
    parts = [("compliers", "Compliers: learn only with a voucher", BLUE),
             ("always_takers", "Always-takers: learn anyway", ORANGE),
             ("never_takers", "Never-takers: never learn", GRAY)]
    fig, ax = plt.subplots(figsize=(11, 3.8))
    left = [0.0] * 3
    for col_, lab, colr in parts:
        vals = c[col_].to_numpy()
        ax.barh(labels, vals, left=left, color=colr, height=0.6, edgecolor="white",
                linewidth=2, label=lab)
        for i, v in enumerate(vals):
            ax.text(left[i] + v / 2, i, f"{v:.0%}", ha="center", va="center", fontsize=15,
                    fontweight="bold", color="white")
        left = [a + b for a, b in zip(left, vals)]
    ax.text(1.01, 0, "very uncertain\n(first stage SE 0.37)", va="center", fontsize=12,
            color=INK)
    ax.set_xlim(0, 1); ax.set_xticks([])
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=15)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=3, fontsize=12,
              handlelength=1.2)
    save(fig, "s15_compliance")


if __name__ == "__main__":
    timeline(); funnel(); dag(); compliance()
