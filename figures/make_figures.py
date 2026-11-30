#!/usr/bin/env python
"""make_figures.py -- draw the front-page figure from files this repository ships (no number is typed into a plot).

  gap_history.svg   the width of the proven interval for the trapdoor capacity (ceiling minus floor) at four
                    milestones, from the best published rigorous interval to this release; log scale

Sources (every plotted number is parsed from these files):
  published        PAPER.md, Results table, row "Published, rigorous" (floor 0.5; ceiling log2(3/2), evaluated here)
  LB1 / UB1        bars/RESULT-LB1.md ("certified lower endpoint") and bars/RESULT-UB1.md ("upper endpoint")
  LB4 / first k=15 bars/RESULT-LB4.md ("Interval with REFEREE-UB3: floor <= C <= ceiling")
  this release     transcripts/floor-lb5/cert_fL6_10_8_6_N24_nb15_lead.log ("CERTIFIED LOWER ENDPOINT") and
                   transcripts/push1/p3_verify.out ("claimed_rho_upper = ...: PASS")

usage (from anywhere):  python figures/make_figures.py        writes the SVG next to this script
Requires matplotlib. Paths are resolved relative to this file. (The version 1.0 figure, figures/gap_history.png,
is drawn by code/figure/make_gap_history.py and is kept unchanged.)
"""
import logging
import math
import os
import re
from decimal import Decimal, ROUND_CEILING

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)   # a missing fallback font is not an error
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BG, BORDER, GRID, TICK, TEXT, ACC = "#1c2026", "#2f353d", "#22272e", "#9aa4ae", "#e8edf2", "#39ff14"
plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "certified-trapdoor-channel",
                     "font.family": ["Segoe UI", "Helvetica", "Arial", "sans-serif"],
                     "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "axes.edgecolor": BORDER,
                     "axes.labelcolor": TEXT, "text.color": TEXT, "xtick.color": TICK, "ytick.color": TICK,
                     "grid.color": GRID, "grid.linewidth": 0.8, "axes.titlecolor": TEXT, "font.size": 11})


def rd(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8").read()


def one(pattern, rel):
    m = re.findall(pattern, rd(rel))
    if len(m) != 1:
        raise SystemExit("expected exactly one match in %s, found %d" % (rel, len(m)))
    return m[0]


def milestones():
    pub_lo = Decimal(one(r"\| Published, rigorous \| ([0-9.]+) < C ≤ log2\(3/2\)", "PAPER.md"))
    pub_hi = Decimal(repr(math.log2(1.5)))          # log2(3/2) as a double; only its first digits matter here
    lb1 = Decimal(one(r"certified lower endpoint ([0-9.]+)", "bars/RESULT-LB1.md"))
    ub1 = Decimal(one(r"upper endpoint ([0-9.]+) \(arb ball", "bars/RESULT-UB1.md"))
    lb4, ub15 = one(r"Interval with REFEREE-UB3: ([0-9.]+) <= C <= ([0-9.]+)", "bars/RESULT-LB4.md")
    lo = Decimal(one(r"CERTIFIED LOWER ENDPOINT: ([0-9.]+)", "transcripts/floor-lb5/cert_fL6_10_8_6_N24_nb15_lead.log"))
    hi = Decimal(one(r"claimed_rho_upper = ([0-9.]+): PASS", "transcripts/push1/p3_verify.out"))
    return [("best published\nrigorous interval", pub_lo, pub_hi),
            ("first certified\nfloor and ceiling\n(LB1, UB1)", lb1, ub1),
            ("order-9 floor,\norder-15 ceiling",Decimal(lb4), Decimal(ub15)),
            ("this release", lo, hi)]


def up(x, sig=4):
    """x rounded up to `sig` significant digits, as a short label."""
    q = Decimal(1).scaleb(x.adjusted() - sig + 1)
    v = (x / q).to_integral_value(rounding=ROUND_CEILING) * q
    s = "%.*e" % (sig - 1, v)
    m, e = s.split("e")
    return m if int(e) == 0 else ("%s" % v.normalize() if int(e) >= -3 else "%s×10^%d" % (m, int(e)))


def save(fig, name):
    fig.patch.set_edgecolor(BORDER); fig.patch.set_linewidth(2)
    fig.savefig(os.path.join(HERE, name), format="svg", metadata={"Date": None})
    plt.close(fig)
    print("wrote figures/" + name)


def fig_gap():
    M = milestones()
    gaps = [hi - lo for _, lo, hi in M]
    if any(g <= 0 for g in gaps):
        raise SystemExit("a floor is not below its ceiling")
    x = list(range(len(M)))
    fig, ax = plt.subplots(figsize=(9, 4.6))
    ax.set_yscale("log")
    ax.plot(x, [float(g) for g in gaps], "-", color=ACC, lw=2, zorder=2)
    ax.plot(x, [float(g) for g in gaps], "o", ms=9, color=ACC, zorder=3)
    for i, g in enumerate(gaps):
        lab = up(g)
        if "×10^" in lab:
            m, e = lab.split("×10^")
            lab = r"$%s\times10^{%s}$" % (m, e)
        below = g < Decimal("0.0001")
        ax.annotate(lab, (i, float(g)), xytext=(0, -13 if below else 11), textcoords="offset points", ha="center",
                    va="top" if below else "bottom",
                    color=TEXT, fontsize=11)
    ax.set_xticks(x); ax.set_xticklabels([m[0] for m in M], fontsize=10)
    ax.set_xlim(-0.45, len(M) - 0.55)
    ax.set_ylim(1e-5, 0.6)
    ax.set_ylabel("width of the proven interval\n(bits per drop, log scale)")
    ax.grid(True, axis="y", which="major")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    save(fig, "gap_history.svg")
    for (name, lo, hi), g in zip(M, gaps):
        print("%-40s %s .. %s  width %s" % (name.replace("\n", " "), lo, hi, up(g)))


if __name__ == "__main__":
    fig_gap()
