"""
Generate clean, publication-grade static figures for the binary-effort
Shapiro-Stiglitz / Limited-Liability Topic 8 deck (deck_binary.qmd).

Unified exact-integer parameterization (zero approximations):
  - Effort cost if working (e=1): c = 2 ($/hr)
  - Shirking (e=0): output = 0, cost = 0, detected with prob p = 0.5
  - UI benefit: b = 4 ($/hr), Labor force: L_bar = 100
  - Job-finding rate: q(N) = N / 100 = 1 - u
  - Labor demand: L^D(w): w = 40 - 0.2 N
  - GE No-Shirking Condition: w^NS(N) = b + c / (p * u) = 4 + 2 / (0.5 * u)
  - Exact GE Equilibrium E*: N* = 80, u* = 20%, w* = 24, u_bar* = 20, Rent = 2
  - Walrasian full employment E^c: N = 100, w^c = 20
  - Partial Eq (at u_bar = 20): PC wage = 22, IC wage = 24, Rent = 2
  - Firm output per worker Y = 28 => job-destruction threshold p = 0.25

Outputs (saved in ./figs/):
  1. fig_binary_worker_ic.png   (Work vs. Shirk payoffs & employment rent)
  2. fig_binary_monitoring.png  (Wage w vs. monitoring p: PC, IC rent, DWL breakdown)
  3. fig_binary_ge.png          (Exact Shapiro-Stiglitz GE involuntary unemployment)
"""

import os
import numpy as np
import matplotlib.pyplot as plt

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figs")
os.makedirs(OUT_DIR, exist_ok=True)

BG = "#fdfdfb"
NAVY = "#24325c"
AMBER = "#b8842a"
RUST = "#a04434"
GREEN = "#2d6a4f"
SLATE = "#5a6578"
GRID = "#e5e9f0"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "savefig.dpi": 220,
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "axes.edgecolor": NAVY,
    "axes.linewidth": 1.1,
    "axes.labelcolor": NAVY,
    "axes.labelsize": 11,
    "axes.titlesize": 12.2,
    "axes.titleweight": "bold",
    "axes.titlecolor": NAVY,
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "xtick.labelsize": 9.8,
    "ytick.labelsize": 9.8,
    "mathtext.fontset": "cm",
})


def style_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, color=GRID, linewidth=0.7, zorder=0)
    ax.set_axisbelow(True)


# ===========================================================================
# CHART A: Worker Payoff vs. Wage w (Work vs. Shirk & Employment Rent)
#   u_bar = 20, c = 2, p = 0.5 => PC at w = 22, IC at w^NS = 24, Rent = 2
# ===========================================================================
def make_fig_binary_worker_ic():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.13, right=0.96, bottom=0.13, top=0.90)

    u_bar = 20.0
    c = 2.0
    p = 0.5
    w_pc = u_bar + c          # 22
    w_ns = u_bar + c / p      # 24

    w = np.linspace(19.5, 29.0, 300)
    u_work = w - c
    u_shirk = (1.0 - p) * w + p * u_bar
    # Shirk line if a $2 fine were allowed (w_caught = 18 < u_bar, violating LL)
    u_shirk_fine = (1.0 - p) * w + p * (u_bar - 2.0)

    # Shaded regions: Shirk (w < 24) vs Work (w >= 24)
    ax.axvspan(19.5, w_ns, color=RUST, alpha=0.06, zorder=1)
    ax.axvspan(w_ns, 29.0, color=GREEN, alpha=0.06, zorder=1)

    ax.plot(w, u_work, color=NAVY, lw=2.5, zorder=4)
    ax.plot(w, u_shirk, color=RUST, lw=2.3, ls="--", zorder=4)
    ax.plot(w, u_shirk_fine, color=RUST, lw=1.4, ls=":", alpha=0.65, zorder=3)
    ax.axhline(u_bar, color=SLATE, ls=":", lw=1.5, zorder=3)

    # Vertical drop lines at w_pc = 22 and w_ns = 24
    ax.plot([w_pc, w_pc], [17.5, u_bar], color=SLATE, ls=":", lw=1.1, zorder=2)
    ax.plot([w_ns, w_ns], [17.5, w_ns - c], color=GREEN, ls=":", lw=1.3, zorder=2)

    # Employment rent double-arrow at w_ns = 24 (from u_bar=20 to u_work=22)
    ax.annotate(
        "", xy=(w_ns, w_ns - c), xytext=(w_ns, u_bar),
        arrowprops=dict(arrowstyle="<->", color=AMBER, lw=2.2, mutation_scale=11),
        zorder=7
    )
    ax.text(w_ns + 0.35, 21.0, "Limited-liability\nrent = $2",
            color=AMBER, fontsize=8.6, fontweight="bold", ha="left", va="center")

    # Key points
    ax.scatter([w_pc], [u_bar], color=SLATE, s=56, zorder=6, edgecolor="white", lw=1.1)
    ax.scatter([w_ns], [w_ns - c], color=GREEN, s=72, zorder=7, edgecolor="white", lw=1.2)

    # Clean direct labels
    ax.text(28.5, 28.5 - c + 0.35, r"Work: $w - c$", color=NAVY, fontsize=9.4,
            fontweight="bold", ha="right", va="bottom")
    ax.text(28.7, 23.45, r"Shirk at LL: $(1-p)w + p\bar{u}$",
            color=RUST, fontsize=8.9, fontweight="bold", ha="right", va="top")
    ax.text(28.7, 21.95, r"Shirk w/ fine (violates LL)",
            color=RUST, fontsize=8.0, alpha=0.85, style="italic", ha="right", va="top")
    ax.text(28.7, u_bar - 0.25, r"Fallback / LL floor ($\bar{u} = 20$)", color=SLATE,
            fontsize=8.6, fontweight="bold", ha="right", va="top")

    ax.text(21.6, 25.8, "Shirk zone\n($e^*(w)=0$)", color=RUST, fontsize=8.8,
            fontweight="bold", ha="center", va="top")
    ax.text(26.5, 26.2, "Work zone\n($e^*(w)=1$)", color=GREEN, fontsize=8.8,
            fontweight="bold", ha="center", va="top")

    ax.text(w_ns - 0.25, w_ns - c + 0.45, r"$IC$ binds", color=GREEN,
            fontsize=9.0, fontweight="bold", ha="right", va="bottom")

    ax.set_xlim(19.5, 29.0)
    ax.set_ylim(17.5, 27.6)
    ax.set_xticks([20, 22, 24, 26, 28])
    ax.set_xticklabels(["20", r"$w^{PC}=22$", r"$w^{NS}=24$", "26", "28"])
    ax.set_yticks([18, 20, 22, 24, 26])
    ax.set_xlabel("Wage $w$ (dollars/hour)")
    ax.set_ylabel("Worker expected payoff")
    ax.set_title("Stage 2 (Agent): Work vs. Shirk Payoffs & Rent")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_binary_worker_ic.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# CHART B: Wage w vs. Monitoring Quality p (PC, IC Rent & Market Breakdown)
#   u_bar = 20, c = 2, Y = 28 => PC = 22, IC = 20 + 2/p, breakdown p < 0.25
# ===========================================================================
def make_fig_binary_monitoring():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.13, right=0.96, bottom=0.13, top=0.90)

    u_bar = 20.0
    c = 2.0
    Y = 28.0
    w_pc = u_bar + c  # 22.0
    p_min = c / (Y - u_bar)  # 0.25

    p_grid = np.linspace(0.14, 1.0, 400)
    w_ic = u_bar + c / p_grid

    # Shaded breakdown region (p < 0.25)
    ax.axvspan(0.0, p_min, color=RUST, alpha=0.12, zorder=1)

    # Shaded employment rent between PC (22) and IC (20 + 2/p) for p >= 0.25
    p_rent = np.linspace(p_min, 1.0, 300)
    ax.fill_between(p_rent, w_pc, u_bar + c / p_rent, color=AMBER, alpha=0.20, zorder=2)

    # Curves
    ax.plot(p_grid, w_ic, color=NAVY, lw=2.5, zorder=5)
    ax.axhline(w_pc, color=SLATE, lw=1.9, ls="--", zorder=4)
    ax.axhline(Y, color=GREEN, lw=2.0, ls="-.", zorder=4)
    ax.axvline(p_min, color=RUST, lw=1.2, ls=":", zorder=3)

    # Baseline point at p = 0.5 (w^NS = 24) and threshold point at p = 0.25 (w = 28)
    ax.scatter([0.5], [24.0], color=AMBER, s=70, zorder=7, edgecolor="white", lw=1.2)
    ax.scatter([p_min], [Y], color=RUST, s=58, zorder=7, edgecolor="white", lw=1.1)
    ax.scatter([1.0], [w_pc], color=SLATE, s=52, zorder=7, edgecolor="white", lw=1.1)

    # Clean direct labels
    ax.text(0.51, 24.45, r"Baseline ($p=0.5, w=24$)", color=NAVY,
            fontsize=8.6, fontweight="bold", ha="left", va="bottom")
    ax.text(0.98, Y + 0.45, r"Output per worker $Y = 28$", color=GREEN,
            fontsize=9.0, fontweight="bold", ha="right", va="bottom")
    ax.text(0.99, w_pc - 0.45, r"Complete-contract $w^{PC} = \bar{u}+c = 22$",
            color=SLATE, fontsize=8.5, fontweight="bold", ha="right", va="top")
    ax.text(0.36, 30.8, r"No-shirking $w^{NS} = \bar{u} + \frac{c}{p}$",
            color=NAVY, fontsize=9.3, fontweight="bold", ha="left")

    # Shaded region labels
    ax.text(0.125, 25.0, "Market\nbreakdown\n($w^{NS} > Y$)\nDWL!",
            color=RUST, fontsize=8.4, fontweight="bold", ha="center", va="center")
    ax.annotate(
        "Employment rent\n(paid to worker)",
        xy=(0.36, 23.9), xytext=(0.43, 19.7),
        color=AMBER, fontsize=8.5, fontweight="bold", ha="center",
        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.4, mutation_scale=10),
        zorder=8
    )

    ax.set_xlim(0.0, 1.04)
    ax.set_ylim(18.5, 34.5)
    ax.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticklabels(["0", r"$p_{\min}=0.25$", "0.50", "0.75", "1.0"])
    ax.set_yticks([20, 22, 24, 28, 32])
    ax.set_xlabel("Monitoring / detection probability $p$")
    ax.set_ylabel("Wage $w$ (dollars/hour)")
    ax.set_title("Monitoring, Rents & Market Breakdown ($e \\in \\{0, 1\\}$)")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_binary_monitoring.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# CHART C: Exact Shapiro-Stiglitz GE Equilibrium
#   b = 4, c = 2, p = 0.5, L_bar = 100, q(N) = N/100 => 1 - q(N) = u
#   w^NS(N) = 4 + 4 / (1 - N/100),  L^D(w): w = 40 - 0.2 N
#   Exact E*: N* = 80, u* = 20%, w* = 24, u_bar* = 20
#   Walrasian E^c: N = 100, w^c = 20
# ===========================================================================
def make_fig_binary_ge():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.95, bottom=0.13, top=0.90)

    b = 4.0
    c = 2.0
    p = 0.5
    n_ns = np.linspace(0.0, 91.5, 500)
    w_ns = b + c / (p * (1.0 - n_ns / 100.0))

    n_d = np.linspace(0.0, 100.0, 200)
    w_d = 40.0 - 0.2 * n_d

    ax.plot(n_ns, w_ns, color=RUST, lw=2.5, zorder=4)
    ax.plot(n_d, w_d, color=NAVY, lw=2.5, zorder=4)

    ax.axvline(100.0, color=SLATE, ls="--", lw=1.7, zorder=2)
    ax.axvspan(80.0, 100.0, color=RUST, alpha=0.11, zorder=1)

    ax.plot([80.0, 80.0], [0, 24.0], color=GREEN, ls="--", lw=1.2, zorder=3)
    ax.plot([0, 80.0], [24.0, 24.0], color=GREEN, ls="--", lw=1.2, zorder=3)
    ax.plot([0, 100.0], [20.0, 20.0], color=SLATE, ls=":", lw=1.1, zorder=2)

    ax.scatter([80.0], [24.0], color=GREEN, s=70, zorder=6, edgecolor="white", lw=1.2)
    ax.scatter([100.0], [20.0], color=SLATE, s=54, zorder=6, edgecolor="white", lw=1.1)

    ax.annotate(
        "", xy=(99.4, 4.5), xytext=(80.6, 4.5),
        arrowprops=dict(arrowstyle="<->", color=RUST, lw=1.8),
        zorder=5
    )
    ax.text(90.0, 6.2, "Involuntary\nunemployment\n($u^*=20\\%$)", color=RUST,
            fontsize=8.2, fontweight="bold", ha="center", va="bottom")

    ax.text(78.5, 26.8, r"$E^*$", color=GREEN, fontsize=11.0, fontweight="bold", ha="right")
    ax.text(101.8, 20.0, r"$E^c$", color=SLATE, fontsize=10.2, fontweight="bold", ha="left", va="center")

    ax.text(22.0, 40.0 - 0.2 * 22.0 + 1.4, r"Labor demand $L^D(w)$",
            color=NAVY, fontsize=9.5, fontweight="bold")
    ax.text(35.0, 14.8, r"No-shirking $w^{NS}(N) = b + \frac{c}{p\,u}$",
            color=RUST, fontsize=9.2, fontweight="bold", ha="center")
    ax.text(101.5, 38.0, r"Labor" + "\n" + r"force $\bar{L}$",
            color=SLATE, fontsize=8.8, fontweight="bold", ha="left", va="center")

    ax.set_xlim(0, 114)
    ax.set_ylim(0, 44)
    ax.set_xticks([0, 50, 80, 100])
    ax.set_xticklabels(["0", "50", r"$N^*=80$", r"$\bar{L}=100$"])
    ax.set_yticks([8, 20, 24, 35])
    ax.set_yticklabels(["8", r"$w^c=20$", r"$w^*=24$", "35"])
    ax.set_xlabel("Aggregate Employment $N$")
    ax.set_ylabel("Wage $w$ (dollars/hour)")
    ax.set_title("Shapiro-Stiglitz Equilibrium: Unemployment as Discipline")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_binary_ge.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# CHART A2: Stage 1 (Principal) — Firm Profit Cliff Pi(w) = e*(w)*Y - w
#   Y = 28, w^PC = 22 (complete-contract profit = +6), w^NS = 24 (profit = +4)
#   For w < 24: e*(w) = 0 => Pi(w) = -w < 0 (firm shuts down, Pi = 0)
#   At w = 24: profit jumps up to peak Pi* = +4; for w > 24: Pi(w) = 28 - w
# ===========================================================================
def make_fig_binary_firm_profit():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.13, right=0.96, bottom=0.13, top=0.90)

    Y = 28.0
    w_pc = 22.0
    w_ns = 24.0

    w_low = np.linspace(19.5, w_ns, 150)
    w_high = np.linspace(w_ns, 29.0, 200)

    # Shaded regions
    ax.axvspan(19.5, w_ns, color=RUST, alpha=0.06, zorder=1)
    ax.axvspan(w_ns, 29.0, color=GREEN, alpha=0.06, zorder=1)

    # Zero-profit line (shut down)
    ax.axhline(0.0, color=SLATE, ls="--", lw=1.3, zorder=3)

    # Complete-contract dashed extension (what Pi would be if e=1 were enforceable for w < 24)
    w_cc = np.linspace(w_pc, w_ns, 100)
    ax.plot(w_cc, Y - w_cc, color=SLATE, lw=1.6, ls=":", zorder=3)

    # Actual firm profit Pi(w) = e*(w)Y - w (capped visually at bottom of plot for w < 24)
    # Show shut-down option Pi = 0 vs. paying w < 24 and getting shirking (Pi < 0)
    ax.plot(w_high, Y - w_high, color=NAVY, lw=2.6, zorder=5)
    # Vertical cliff jump at w = 24
    ax.plot([w_ns, w_ns], [-4.5, Y - w_ns], color=RUST, lw=1.8, ls=":", zorder=4)

    # Show negative-profit shirking region below 0 (schematic drop to -w)
    ax.annotate(
        "", xy=(w_ns - 0.15, -4.2), xytext=(w_ns - 0.15, Y - w_ns - 0.3),
        arrowprops=dict(arrowstyle="-|>", color=RUST, lw=1.8, mutation_scale=11),
        zorder=6
    )

    # Key points
    ax.scatter([w_ns], [Y - w_ns], color=GREEN, s=78, zorder=7, edgecolor="white", lw=1.3)
    ax.scatter([w_pc], [Y - w_pc], color=BG, s=64, zorder=7, edgecolor=SLATE, lw=1.8)

    # Drop lines
    ax.plot([w_pc, w_pc], [-5.0, Y - w_pc], color=SLATE, ls=":", lw=1.0, zorder=2)

    # Clean direct labels
    ax.text(w_ns + 0.3, Y - w_ns + 0.55, r"Optimum $w^* = w^{NS} = 24$" + "\n" + r"($\Pi^* = 28 - 24 = \$4$)",
            color=GREEN, fontsize=8.9, fontweight="bold", ha="left", va="bottom")
    ax.text(w_pc - 0.15, Y - w_pc + 0.45, r"Complete contract" + "\n" + r"($w^{PC}=22,\; \Pi=\$6$)",
            color=SLATE, fontsize=8.4, fontweight="bold", ha="center", va="bottom")
    ax.text(26.1, 2.25, r"$\Pi(w) = Y - w$", color=NAVY,
            fontsize=9.3, fontweight="bold", ha="left", va="bottom")

    ax.text(21.6, -2.2, "Shirk zone ($w < 24$):\n" + r"$e^*(w)=0 \Rightarrow \Pi = -w < 0$" + "\n" + r"(firm shuts down: $\Pi=0$)",
            color=RUST, fontsize=8.4, fontweight="bold", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.28", fc="#fdfdfb", ec=RUST, lw=0.8, alpha=0.92))

    ax.text(19.75, 0.28, r"Shut down ($\Pi = 0$)", color=SLATE, fontsize=8.3, fontweight="bold", ha="left", va="bottom")

    ax.set_xlim(19.5, 29.0)
    ax.set_ylim(-5.0, 8.6)
    ax.set_xticks([20, 22, 24, 26, 28])
    ax.set_xticklabels(["20", r"$w^{PC}=22$", r"$w^*=24$", "26", "28"])
    ax.set_yticks([-4, 0, 4, 6, 8])
    ax.set_xlabel("Wage $w$ (dollars/hour)")
    ax.set_ylabel("Firm profit $\\Pi(w)$ (dollars/hour)")
    ax.set_title("Stage 1 (Principal): Firm Profit Cliff $\\Pi(w) = e^*(w)Y - w$")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_binary_firm_profit.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# CHART D (Option 2): Contract Space (w_caught, w) — Topic 5 State-Space Axes!
#   u_bar = 20, c = 2, p = 0.5 => c/p = 4
#   45-deg line: w = w_caught (no penalty / full insurance)
#   (PC): w >= 22  (horizontal line, feasible above)
#   (LL): w_caught >= 20  (vertical wall, feasible to the right)
#   (IC): w >= w_caught + 4  (45-deg parallel line, feasible above)
#   Optimal w/ LL: E* = (20, 24); Optimal w/o LL (fine allowed): F* = (18, 22)
# ===========================================================================
def make_fig_binary_contract_space():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.13, right=0.96, bottom=0.13, top=0.90)

    u_bar = 20.0
    c = 2.0
    p = 0.5
    w_pc = u_bar + c          # 22
    gap = c / p               # 4
    w_ns = u_bar + gap        # 24

    wc_grid = np.linspace(15.5, 25.0, 300)
    w_ic = wc_grid + gap

    # Shaded feasible set (PC & IC & LL): w_caught >= 20, w >= w_caught + 4
    wc_feas = np.linspace(u_bar, 25.0, 200)
    ax.fill_between(wc_feas, wc_feas + gap, 29.0, color=GREEN, alpha=0.18, zorder=2)

    # Shaded LL-violating region (left of w_caught = 20)
    ax.axvspan(15.5, u_bar, color=RUST, alpha=0.07, zorder=1)

    # Faint 45-degree reference line (w = w_caught: no penalty / full insurance)
    ax.plot(wc_grid, wc_grid, color=SLATE, lw=1.2, ls=":", alpha=0.7, zorder=2)
    ax.text(24.6, 24.15, r"$45^\circ$ ($w = w_{\mathrm{caught}}$, no penalty)",
            color=SLATE, fontsize=7.9, style="italic", ha="right", va="top")

    # Constraint lines
    ax.axhline(w_pc, color=SLATE, lw=2.0, ls="--", zorder=4)          # PC: w = 22
    ax.axvline(u_bar, color=RUST, lw=2.2, ls="-", zorder=4)           # LL: w_caught = 20
    ax.plot(wc_grid, w_ic, color=NAVY, lw=2.4, zorder=5)              # IC: w = w_caught + 4

    # Firm objective arrow: minimize w (push straight DOWN!)
    ax.annotate(
        "", xy=(17.6, 26.0), xytext=(17.6, 28.3),
        arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.8, mutation_scale=11),
        zorder=6
    )
    ax.text(17.85, 27.15, "Lower $w$ =\nhigher profit", color=NAVY,
            fontsize=8.4, fontweight="bold", ha="left", va="center")

    # Vertical LL Rent double-arrow between w^PC = 22 and w^NS = 24 at w_caught = 20
    ax.annotate(
        "", xy=(u_bar + 0.55, w_ns), xytext=(u_bar + 0.55, w_pc),
        arrowprops=dict(arrowstyle="<->", color=AMBER, lw=2.0, mutation_scale=10),
        zorder=7
    )
    ax.text(u_bar + 0.85, 23.0, "LL Rent = $2", color=AMBER, fontsize=8.7,
            fontweight="bold", ha="left", va="center")

    # Key corners: E* = (20, 24) [IC & LL], F* = (18, 22) [PC & IC], C* = (22, 22) [Complete]
    ax.scatter([u_bar], [w_ns], color=GREEN, s=80, zorder=8, edgecolor="white", lw=1.3)
    ax.scatter([u_bar - 2.0], [w_pc], color=BG, s=66, zorder=8, edgecolor=SLATE, lw=1.8)
    ax.scatter([w_pc], [w_pc], color=NAVY, s=72, zorder=8, edgecolor="white", lw=1.3)

    # Direct labels
    ax.text(u_bar - 0.2, w_ns + 0.35, r"$E^* = (20, 24)$" + "\n(optimal w/ LL)",
            color=GREEN, fontsize=8.8, fontweight="bold", ha="right", va="bottom")
    ax.text(u_bar - 2.0, w_pc - 0.45, r"$F^* = (18, 22)$" + "\n(zero-rent fine,\nviolates LL)",
            color=SLATE, fontsize=8.1, fontweight="bold", ha="center", va="top")
    ax.text(w_pc + 0.2, w_pc - 0.35, r"$C^* = (22, 22)$" + "\n(complete contract)",
            color=NAVY, fontsize=8.4, fontweight="bold", ha="left", va="top")

    ax.text(15.75, w_pc + 0.2, r"$\mathbf{(PC)}$: $w \geq 22$", color=SLATE,
            fontsize=8.7, fontweight="bold", ha="left", va="bottom")
    ax.text(24.75, 27.6, r"$\mathbf{(IC)}$: $w \geq w_{\mathrm{caught}} + \frac{c}{p}$",
            color=NAVY, fontsize=8.7, fontweight="bold", ha="right", va="top")
    ax.text(u_bar + 0.18, 19.3, r"$\mathbf{(LL)}$: $w_{\mathrm{caught}} \geq \bar{u} = 20$",
            color=RUST, fontsize=8.6, fontweight="bold", ha="left", va="bottom")
    ax.text(21.45, 27.55, "Feasible contracts\n(PC $\\cap$ IC $\\cap$ LL)",
            color=GREEN, fontsize=8.4, fontweight="bold", ha="center", va="center")

    ax.set_xlim(15.5, 25.0)
    ax.set_ylim(19.0, 29.0)
    ax.set_xticks([16, 18, 20, 22, 24])
    ax.set_xticklabels(["16", "18", r"$\bar{u}=20$", "22", "24"])
    ax.set_yticks([20, 22, 24, 26, 28])
    ax.set_yticklabels(["20", r"$w^{PC}=22$", r"$w^{NS}=24$", "26", "28"])
    ax.set_xlabel("Payoff if caught $w_{\\mathrm{caught}}$ (dollars/hour)")
    ax.set_ylabel("Wage if not caught $w$ (dollars/hour)")
    ax.set_title("Contract Space $(w_{\\mathrm{caught}}, w)$: PC, IC & Limited Liability")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_binary_contract_space.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# CHART D2, E & F: Matched 3-Slide Sequence — Consumption Smoothing,
#   Moral Hazard in Insurance, & Limited Liability / Credit Rationing
#   Identical figsize, margins, and axes (xlim 0..96, ylim 0..120) so the
#   IC curve and vertical LL wall (c_b >= 16) overlay seamlessly across Slides 5-7!
#   u(c) = sqrt(c), p = 0.5, q = 0.25 => Delta p = 0.25, B = 1.5 => B/Delta p = 6
#   Endowment E = (1, 89), Fair-odds / zero-profit line: c_b + c_g = 90
#   F* = (45, 45) [CE = 45], M* = (9, 81) [CE = 36], IC & LL corner = (16, 100)
# ===========================================================================
def make_fig_moral_hazard_smoothing():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.96, bottom=0.13, top=0.90)

    cb_line = np.linspace(0.0, 90.0, 300)
    cg_line = 90.0 - cb_line
    c45 = np.linspace(0.0, 96.0, 200)

    # Main lines (identical coordinates to Plots 2 & 3)
    ax.plot(c45, c45, color=SLATE, lw=1.3, ls=":", zorder=2)
    ax.plot(cb_line, cg_line, color=NAVY, lw=2.3, zorder=4)

    # Indifference curves: EU(E) and EU(F*)
    def plot_eu_curve(EU, col, ls, lw, alpha=1.0, cb_min=0.3, cb_max=88.0):
        cb = np.linspace(cb_min, cb_max, 400)
        val = 2.0 * EU - np.sqrt(cb)
        mask = (val > 0) & (val ** 2 <= 119.0)
        ax.plot(cb[mask], val[mask] ** 2, color=col, ls=ls, lw=lw, alpha=alpha, zorder=3)

    eu_E = 0.5 * (np.sqrt(1.0) + np.sqrt(89.0))
    plot_eu_curve(eu_E,          SLATE, "--", 1.7, alpha=0.80, cb_min=0.3, cb_max=48.0)
    plot_eu_curve(np.sqrt(45.0), GREEN, "-",  2.0, alpha=0.92, cb_min=8.0, cb_max=88.0)

    # Drop lines for F* = (45, 45)
    ax.plot([45.0, 45.0], [0.0, 45.0], color=GREEN, ls=":", lw=1.1, zorder=2)
    ax.plot([0.0, 45.0], [45.0, 45.0], color=GREEN, ls=":", lw=1.1, zorder=2)

    # Subtle arrow along fair-odds line from E toward F*
    ax.annotate(
        "", xy=(39.5, 50.5), xytext=(6.5, 83.5),
        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.9, mutation_scale=12),
        zorder=6
    )
    ax.text(31.5, 76.5, "Full insurance\n(risk transfer)", color=AMBER,
            fontsize=8.3, fontweight="bold", ha="left", va="bottom")

    # Key points: E = (1, 89), F* = (45, 45) (feasible optimum -> solid GREEN)
    ax.scatter([1.0],  [89.0], color=NAVY,  s=56, zorder=7, edgecolor="white", lw=1.1)
    ax.scatter([45.0], [45.0], color=GREEN, s=80, zorder=8, edgecolor="white", lw=1.3)

    # Minimal point labels (identical coordinates to Plots 2 & 3)
    ax.text(2.8, 91.5, r"$E$", color=NAVY, fontsize=10.5, fontweight="bold", ha="left", va="bottom")
    ax.text(47.2, 47.2, r"$F^*$", color=GREEN, fontsize=11.2, fontweight="bold", ha="left", va="bottom")

    ax.text(84.5, 88.5, r"$45^\circ$ ($c_g = c_b$)", color=SLATE,
            fontsize=8.3, style="italic", ha="center", va="bottom")
    ax.text(72.0, 41.0, r"$EU(F^*)$", color=GREEN, fontsize=8.6, fontweight="bold", ha="left")
    ax.text(28.0, 17.5, r"$EU(E)$", color=SLATE, fontsize=8.5, fontweight="bold", ha="left")
    ax.text(62.0, 4.0, "Fair-odds line\n($c_b + c_g = 90$)", color=NAVY,
            fontsize=8.3, fontweight="bold", ha="center", va="bottom")

    ax.set_xlim(0, 96)
    ax.set_ylim(0, 120)
    ax.set_xticks([0, 45, 90])
    ax.set_xticklabels(["0", "45", "90"])
    ax.set_yticks([0, 45, 90, 120])
    ax.set_yticklabels(["0", "45", "90", "120"])
    ax.set_xlabel("Bad-state consumption $c_b$")
    ax.set_ylabel("Good-state consumption $c_g$")
    ax.set_title("Full Consumption Smoothing ($u(c) = \\sqrt{c}$, No Moral Hazard)")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_moral_hazard_smoothing.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


def _draw_mh_base(ax):
    cb_line = np.linspace(0.0, 90.0, 300)
    cg_line = 90.0 - cb_line
    c45 = np.linspace(0.0, 96.0, 200)

    # IC curve: c_g = (sqrt(c_b) + 6)^2  (hits c_g = 120 at c_b ~= 24.55)
    cb_ic = np.linspace(0.0, 24.55, 400)
    cg_ic = (np.sqrt(cb_ic) + 6.0) ** 2

    # Main lines
    ax.plot(c45, c45, color=SLATE, lw=1.3, ls=":", zorder=2)
    ax.plot(cb_line, cg_line, color=NAVY, lw=2.3, zorder=4)
    ax.plot(cb_ic, cg_ic, color=RUST, lw=2.5, zorder=5)

    # Drop lines for M* = (9, 81)
    ax.plot([9.0, 9.0], [0.0, 81.0], color=GREEN, ls=":", lw=1.1, zorder=2)
    ax.plot([0.0, 9.0], [81.0, 81.0], color=GREEN, ls=":", lw=1.1, zorder=2)

    # Key points: E = (1, 89), M* = (9, 81), F* = (45, 45)
    ax.scatter([1.0],  [89.0], color=NAVY,  s=56, zorder=7, edgecolor="white", lw=1.1)
    ax.scatter([9.0],  [81.0], color=GREEN, s=80, zorder=8, edgecolor="white", lw=1.3)
    ax.scatter([45.0], [45.0], color=BG,    s=70, zorder=8, edgecolor=SLATE, lw=1.9)

    # Minimal point labels
    ax.text(2.8, 91.5, r"$E$", color=NAVY, fontsize=10.5, fontweight="bold", ha="left", va="bottom")
    ax.text(11.3, 81.8, r"$M^*$", color=GREEN, fontsize=11.2, fontweight="bold", ha="left", va="center")
    ax.text(47.2, 47.2, r"$F^*$", color=SLATE, fontsize=11.0, fontweight="bold", ha="left", va="bottom")

    ax.text(84.5, 88.5, r"$45^\circ$ ($c_g = c_b$)", color=SLATE,
            fontsize=8.3, style="italic", ha="center", va="bottom")

    ax.set_xlim(0, 96)
    ax.set_ylim(0, 120)
    ax.set_xticks([0, 9, 16, 36, 45, 90])
    ax.set_xticklabels(["0", "9", "16", "36", "45", "90"])
    ax.set_yticks([0, 45, 81, 100, 120])
    ax.set_yticklabels(["0", "45", "81", "100", "120"])
    ax.set_xlabel("Bad-state consumption $c_b$")
    ax.set_ylabel("Good-state consumption $c_g$")
    style_axes(ax)
    return cb_ic, cg_ic


def make_fig_moral_hazard_insurance():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.96, bottom=0.13, top=0.90)

    cb_ic, cg_ic = _draw_mh_base(ax)

    # Shaded IC-feasible region (above/left of IC curve)
    ax.fill_between(cb_ic, cg_ic, 120.0, color=GREEN, alpha=0.12, zorder=1)

    # Two key indifference curves: EU(F*) and EU(M*)
    def plot_eu_curve(EU, col, ls, lw, alpha=1.0, cb_min=4.0, cb_max=88.0):
        cb = np.linspace(cb_min, cb_max, 400)
        val = 2.0 * EU - np.sqrt(cb)
        mask = (val > 0) & (val ** 2 <= 119.0)
        ax.plot(cb[mask], val[mask] ** 2, color=col, ls=ls, lw=lw, alpha=alpha, zorder=3)

    plot_eu_curve(np.sqrt(45.0), SLATE, "--", 1.8, alpha=0.85, cb_min=8.0, cb_max=88.0)
    plot_eu_curve(6.0,           GREEN, "-",  1.9, alpha=0.90, cb_min=2.0, cb_max=82.0)

    # Highlight CE gap along 45-deg line (no text label—explained in class & slide bullets)
    ax.plot([36.0, 45.0], [36.0, 45.0], color=AMBER, lw=3.8, zorder=6)
    ax.scatter([36.0], [36.0], color=AMBER, s=48, zorder=7, edgecolor="white", lw=1.1)

    ax.text(26.5, 114.0, r"$\mathbf{(IC)}$: $\sqrt{c_g} \geq \sqrt{c_b} + \frac{B}{\Delta p}$",
            color=RUST, fontsize=8.9, fontweight="bold", ha="left", va="top")
    ax.text(72.0, 41.0, r"$EU(F^*)$", color=SLATE, fontsize=8.5, fontweight="bold", ha="left")
    ax.text(55.5, 22.0, r"$EU(M^*)$", color=GREEN, fontsize=8.5, fontweight="bold", ha="left")
    ax.text(62.0, 4.0, "Fair-odds line\n($c_b + c_g = 90$)", color=NAVY,
            fontsize=8.3, fontweight="bold", ha="center", va="bottom")

    ax.set_title("Moral Hazard in Insurance ($u(c) = \\sqrt{c}$, $B/\\Delta p = 6$)")

    out_path = os.path.join(OUT_DIR, "fig_moral_hazard_insurance.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


def make_fig_moral_hazard_credit_rationing():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.96, bottom=0.13, top=0.90)

    cb_ic, cg_ic = _draw_mh_base(ax)

    c_bar = 16.0
    # Shaded LL-violating region (left of c_b = 16)
    ax.axvspan(0.0, c_bar, color=RUST, alpha=0.08, zorder=1)
    ax.axvline(c_bar, color=RUST, lw=2.2, ls="--", zorder=5)

    # Shaded feasible set (IC & LL): c_b >= 16 AND c_g >= (sqrt(c_b) + 6)^2
    mask_feas = cb_ic >= c_bar
    ax.fill_between(cb_ic[mask_feas], cg_ic[mask_feas], 120.0,
                    color=GREEN, alpha=0.22, zorder=2)

    # Lightly shade lender break-even region (c_b + c_g <= 90)
    cb_be = np.linspace(0.0, 90.0, 200)
    ax.fill_between(cb_be, 0.0, 90.0 - cb_be, color=NAVY, alpha=0.04, zorder=0)

    # Highlight the lowest-cost IC & LL corner (16, 100) — strictly above fair-odds line!
    ax.scatter([c_bar], [100.0], color=AMBER, s=78, zorder=8, edgecolor="white", lw=1.3)
    ax.plot([0.0, c_bar], [100.0, 100.0], color=AMBER, ls=":", lw=1.1, zorder=2)

    ax.text(27.0, 119.0, r"$\mathbf{(IC)}$: $\sqrt{c_g} \geq \sqrt{c_b} + \frac{B}{\Delta p}$",
            color=RUST, fontsize=8.8, fontweight="bold", ha="left", va="top")
    ax.text(c_bar + 1.5, 14.0, r"$\mathbf{(LL)}$: $c_b \geq \bar{c} = 16$",
            color=RUST, fontsize=8.8, fontweight="bold", ha="left", va="bottom")
    ax.text(17.8, 100.5, r"$(16, 100)$", color=AMBER, fontsize=8.5,
            fontweight="bold", ha="left", va="top")
    ax.annotate(
        r"$\mathrm{IC} \cap \mathrm{LL}$" + "\n(above zero-profit line\n" + r"$\Rightarrow$ credit rationing!)",
        xy=(20.0, 111.5), xytext=(59.0, 93.0),
        color=GREEN, fontsize=8.4, fontweight="bold", ha="center", va="center",
        arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.4, mutation_scale=10),
        bbox=dict(boxstyle="round,pad=0.26", fc="#fdfdfb", ec=GREEN, lw=0.8, alpha=0.94),
        zorder=8
    )
    ax.text(65.0, 11.0, "Break-even contracts\n($c_b + c_g \\leq 90$)", color=NAVY,
            fontsize=8.3, fontweight="bold", ha="center", va="bottom")

    ax.set_title("Adding Limited Liability ($c_b \\geq \\bar{c}$) $\\Rightarrow$ Credit Rationing")

    out_path = os.path.join(OUT_DIR, "fig_moral_hazard_credit_rationing.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    make_fig_binary_worker_ic()
    make_fig_binary_contract_space()
    make_fig_binary_firm_profit()
    make_fig_binary_monitoring()
    make_fig_binary_ge()
    make_fig_moral_hazard_smoothing()
    make_fig_moral_hazard_insurance()
    make_fig_moral_hazard_credit_rationing()
    print("Generated all eight binary-effort Topic 8 figures cleanly.")
