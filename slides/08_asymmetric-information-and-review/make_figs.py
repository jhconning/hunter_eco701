"""
Generate 5 publication-grade PNG figures for ECO 701 Lecture 08
(Asymmetric Information, Efficiency Wages, Empirical Framing & Final Review).

Unified 1-period model parameters across Slides 10-18 & Widget:
  - w_R = 5, q = 1, c_0 = 4 => a = c_0/q = 4
  - Worker best response: e*(w) = max(0, 1 - a / (w - w_R)), with a = 4
  - Baseline fallback: w_R = 5  =>  Solow tangency w* = 15, e* = 0.60
  - Higher fallback:   w_R' = 12 => Solow tangency w*' = 24, e*' = 2/3
  - GE labor market:   w_R(N) = b + c/(1 - N/100) with b = 2, c = 0.45
                       L^D: w = 40.5 - 0.3 N => N* = 85, w* = 15, u* = 15%
"""

import os
import numpy as np
import matplotlib.pyplot as plt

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
    "mathtext.fontset": "cm",
    "axes.edgecolor": NAVY,
    "axes.linewidth": 1.0,
    "axes.labelcolor": NAVY,
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "text.color": NAVY,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "xtick.labelsize": 8.8,
    "ytick.labelsize": 8.8,
    "legend.fontsize": 8.5,
})

OUT_DIR = r"Y:\Hunter\eco701\slides\08_asymmetric-information-and-review\figs"
os.makedirs(OUT_DIR, exist_ok=True)


def style_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(NAVY)
    ax.spines["bottom"].set_color(NAVY)
    ax.tick_params(colors=SLATE, length=3.5)
    ax.grid(True, color=GRID, linewidth=0.7, zorder=0)


# ===========================================================================
# FIGURE 1: Worker Best-Response Effort Curve e*(w) & Solow Tangency
#   e*(w) = 1 - a / (w - w_R), a = 4
#   Baseline w_R = 5  (threshold 9)  => w* = 15, e* = 0.60
#   Shifted  w_R' = 12 (threshold 16) => w*' = 24, e*' = 2/3
# ===========================================================================
def make_fig_efficiency_wage():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.95, bottom=0.13, top=0.90)

    a = 4.0
    w1 = np.linspace(9.0, 34.0, 350)
    e1 = 1.0 - a / (w1 - 5.0)

    w2 = np.linspace(16.0, 34.0, 350)
    e2 = 1.0 - a / (w2 - 12.0)

    # Isocost rays from origin: e = (e*/w*) w
    w_ray1 = np.linspace(0.0, 22.0, 100)
    w_ray2 = np.linspace(0.0, 32.0, 100)

    ax.plot(w1, e1, color=NAVY, lw=2.4, zorder=4)
    ax.plot(w2, e2, color=GREEN, lw=2.0, ls="--", zorder=3)

    ax.plot(w_ray1, (0.60 / 15.0) * w_ray1, color=AMBER, lw=2.0, zorder=3)
    ax.plot(w_ray2, ((2.0 / 3.0) / 24.0) * w_ray2, color=AMBER, lw=1.4, ls=":", alpha=0.85, zorder=2)

    # Drop lines
    ax.plot([15.0, 15.0], [0, 0.60], color=NAVY, ls=":", lw=1.1, zorder=2)
    ax.plot([24.0, 24.0], [0, 2.0 / 3.0], color=GREEN, ls=":", lw=1.1, zorder=2)
    ax.plot([0, 15.0], [0.60, 0.60], color=SLATE, ls=":", lw=1.0, zorder=2)

    # Shift arrow between thresholds 9 and 16
    ax.annotate(
        "", xy=(15.6, 0.045), xytext=(9.4, 0.045),
        arrowprops=dict(arrowstyle="-|>", color=RUST, lw=1.7, mutation_scale=11),
        zorder=5
    )

    # Points
    ax.scatter([15.0], [0.60], color=AMBER, s=66, zorder=6, edgecolor="white", lw=1.2)
    ax.scatter([24.0], [2.0 / 3.0], color=GREEN, s=58, zorder=6, edgecolor="white", lw=1.2)

    ax.text(14.3, 0.65, r"$E^*$", color=NAVY, fontsize=11.0, fontweight="bold", ha="right")
    ax.text(24.7, 0.61, r"$E^{*\prime}$", color=GREEN, fontsize=10.8, fontweight="bold", ha="left", va="top")

    ax.text(33.5, 1.0 - a / (33.5 - 5.0) + 0.035, r"$e^*(w)$ ($w_R=5$)", color=NAVY, fontsize=9.2, fontweight="bold", ha="right")
    ax.text(33.5, 1.0 - a / (33.5 - 12.0) - 0.06, r"$e^{*\prime}(w)$" + "\n" + r"($w_R'=12$)",
            color=GREEN, fontsize=8.6, fontweight="bold", ha="right", va="top")
    ax.text(11.8, 0.80, r"Max $e/w$ ray" + "\n" + r"(Solow: $\varepsilon_{e,w}=1$)",
            color=AMBER, fontsize=8.6, fontweight="bold", ha="center")

    ax.set_xlim(0, 34.5)
    ax.set_ylim(0, 0.96)
    ax.set_xticks([0, 9, 15, 24, 32])
    ax.set_xticklabels(["0", "9", r"$w^*=15$", r"$w^{*\prime}=24$", "32"])
    ax.text(16.6, 0.02, "16", color=GREEN, fontsize=8.5, fontweight="bold", ha="left", va="bottom")
    ax.set_yticks([0, 0.3, 0.6, 0.9])
    ax.set_yticklabels(["0", "0.3", r"$e^*=0.6$", "0.9"])
    ax.set_xlabel("Wage $w$ (dollars/hour)")
    ax.set_ylabel("Effort per hour $e^*(w)$")
    ax.set_title(r"Firm Optimization: Solow Tangency on $e^*(w) = 1 - \frac{4}{w - w_R}$")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_efficiency_wage.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# FIGURE 2: General Equilibrium Labor Market — Involuntary Unemployment
#   w_R(N) = 2 + 0.45 / (1 - N/100);  w_NS(N) = w_R(N) + 4 + 2*sqrt(w_R(N) + 4)
#   Labor demand: w_D(N) = 40.5 - 0.3 N
#   Equilibrium: N* = 85, w_R = 5, w* = 15, e* = 0.60, U* = 15 (L_bar = 100)
# ===========================================================================
def make_fig_labor_discipline_ge():
    fig, ax = plt.subplots(figsize=(6.6, 4.7))
    fig.subplots_adjust(left=0.12, right=0.95, bottom=0.13, top=0.90)

    n_ns = np.linspace(0.0, 98.2, 500)
    wr_ns = 2.0 + 0.45 / (1.0 - n_ns / 100.0)
    w_ns = (wr_ns + 4.0) + 2.0 * np.sqrt(wr_ns + 4.0)

    n_d = np.linspace(5.0, 100.0, 200)
    w_d = 40.5 - 0.3 * n_d

    ax.plot(n_ns, w_ns, color=RUST, lw=2.4, zorder=4)
    ax.plot(n_d, w_d, color=NAVY, lw=2.4, zorder=4)

    ax.axvline(100.0, color=SLATE, ls="--", lw=1.7, zorder=2)
    ax.axvspan(85.0, 100.0, color=RUST, alpha=0.10, zorder=1)

    ax.plot([85.0, 85.0], [0, 15.0], color=GREEN, ls="--", lw=1.2, zorder=3)
    ax.plot([0, 85.0], [15.0, 15.0], color=GREEN, ls="--", lw=1.2, zorder=3)
    ax.plot([0, 100.0], [10.5, 10.5], color=SLATE, ls=":", lw=1.0, zorder=2)

    ax.scatter([85.0], [15.0], color=GREEN, s=66, zorder=6, edgecolor="white", lw=1.2)
    ax.scatter([100.0], [10.5], color=SLATE, s=50, zorder=6, edgecolor="white", lw=1.1)

    ax.annotate(
        "", xy=(99.5, 3.0), xytext=(85.5, 3.0),
        arrowprops=dict(arrowstyle="<->", color=RUST, lw=1.8),
        zorder=5
    )
    ax.text(92.5, 4.6, "Involuntary\nunemployment", color=RUST, fontsize=7.5,
            fontweight="bold", ha="center", va="bottom")

    ax.text(85.0, 17.6, r"$E^*$", color=GREEN, fontsize=11.0, fontweight="bold", ha="center")
    ax.text(101.8, 10.5, r"$E^c$", color=SLATE, fontsize=10.0, fontweight="bold", ha="left", va="center")

    ax.text(24.0, 40.5 - 0.3 * 24.0 + 1.8, r"Labor demand $L^D(w)$", color=NAVY, fontsize=9.5, fontweight="bold")
    ax.text(44.0, 7.6, r"No-shirking / wage-setting $w^{NS}(N)$", color=RUST, fontsize=9.2, fontweight="bold", ha="center")
    ax.text(101.5, 34.0, r"Labor" + "\n" + r"force $\bar{L}$", color=SLATE, fontsize=8.8, fontweight="bold", ha="left", va="center")

    ax.set_xlim(0, 113)
    ax.set_ylim(0, 39)
    ax.set_xticks([0, 50, 85, 100])
    ax.set_xticklabels(["0", "50", r"$N^*=85$", r"$\bar{L}=100$"])
    ax.set_yticks([10.5, 15.0, 25.0, 35.0])
    ax.set_yticklabels([r"$w^c$", r"$w^*=15$", "25", "35"])
    ax.set_xlabel("Aggregate Employment $N$")
    ax.set_ylabel("Wage $w$ (dollars/hour)")
    ax.set_title("Labor-Discipline Equilibrium: Unemployment as a Discipline Device")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_labor_discipline_ge.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# FIGURE 0: Worker Effort Cost c(e) & 1-Period Payoff U(e; w)
#   w_R = 5, q = 1.0, c_0 = 4.0  =>  a = c_0 / q = 4
#   U(e; w) = w - c_0 ln(1/(1-e)) - q(1-e)(w - w_R),  PC: U >= w_R = 5
#   w = 8  (< 9): corner e* = 0 (U = 5)
#   w = 12:       interior e* = 3/7 ~= 0.43 (U ~= 5.76)
#   w = 15:       interior e* = 0.60 (U ~= 7.33, baseline Solow optimum)
# ===========================================================================
def make_fig_worker_effort_choice():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 3.85))
    fig.subplots_adjust(left=0.07, right=0.98, bottom=0.15, top=0.87, wspace=0.26)

    w_R = 5.0
    q = 1.0
    c0 = 4.0  # a = c0 / q = 4.0

    e_grid = np.linspace(0.0, 0.94, 400)
    c_vals = c0 * np.log(1.0 / (1.0 - e_grid))

    # --- Left Panel: Convex Effort Cost c(e) ---
    ax1.plot(e_grid, c_vals, color=RUST, lw=2.4, zorder=4)
    ax1.axvline(1.0, color=SLATE, ls="--", lw=1.3, zorder=2)
    ax1.text(0.84, 10.6, r"$e \to 1$" + "\n" + r"($c \to \infty$)", color=SLATE,
             fontsize=8.5, ha="right", va="top")
    ax1.text(0.43, 5.2,
             r"$c(e) = c_0 \ln\!\left(\frac{1}{1-e}\right)$",
             color=RUST, fontsize=9.8, fontweight="bold", ha="center")
    ax1.text(0.10, 7.6, r"$c'(e) > 0$" + "\n" + r"$c''(e) > 0$",
             color=NAVY, fontsize=9.0, ha="left",
             bbox=dict(boxstyle="round,pad=0.3", fc="#f7f6f2", ec=GRID, lw=0.9))

    ax1.set_xlim(0, 1.04)
    ax1.set_ylim(0, 12.0)
    ax1.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax1.set_xticklabels(["0", "0.25", "0.50", "0.75", "1"])
    ax1.set_xlabel("Effort $e$")
    ax1.set_ylabel("Effort disutility $c(e)$")
    ax1.set_title("Convex Cost of Effort $c(e)$")
    style_axes(ax1)

    # --- Right Panel: Worker 1-Period Payoff U(e; w) ---
    def U_fn(e, w):
        return w - c0 * np.log(1.0 / (1.0 - e)) - q * (1.0 - e) * (w - w_R)

    e_v = np.linspace(0.0, 0.90, 400)
    specs = [
        (8.0,  SLATE, "--", 0.0,  r"$w=8$ ($e^*=0$)"),
        (12.0, GREEN, "-",  3/7,  r"$w=12$ ($e^*=0.43$)"),
        (15.0, NAVY,  "-",  0.60, r"$w=15$ ($e^*=0.60$)"),
    ]

    for w_val, col, ls, estar, lbl in specs:
        u_vals = U_fn(e_v, w_val)
        u_star = U_fn(estar, w_val)
        ax2.plot(e_v, u_vals, color=col, lw=2.2 if w_val != 8.0 else 1.8, ls=ls, zorder=4)
        ax2.scatter([estar], [u_star], color=AMBER if w_val == 15.0 else col,
                    s=58, zorder=6, edgecolor="white", lw=1.1)
        if estar > 0:
            ax2.plot([estar, estar], [3.2, u_star], color=col, ls=":", lw=1.1, zorder=2)

    # Direct labels placed cleanly away from curves
    ax2.text(0.60, U_fn(0.60, 15.0) + 0.35, r"$w=15$ ($e^*=0.60$)",
             color=NAVY, fontsize=8.8, fontweight="bold", ha="center")
    ax2.text(0.43, U_fn(0.43, 12.0) + 0.32, r"$w=12$ ($e^*=0.43$)",
             color=GREEN, fontsize=8.6, fontweight="bold", ha="center")
    ax2.text(0.03, 4.35, r"$w=8$ ($e^*=0$)",
             color=SLATE, fontsize=8.4, fontweight="bold", ha="left")

    # Reservation payoff line w_R = 5
    ax2.axhline(w_R, color=RUST, ls="--", lw=1.3, zorder=3)
    ax2.text(0.03, 3.35, r"Fallback $w_R = 5$" + "\n" + r"(PC slack for $w > 9$)",
             color=RUST, fontsize=8.0, fontweight="bold", ha="left", va="bottom")

    ax2.set_xlim(-0.02, 0.94)
    ax2.set_ylim(3.2, 8.4)
    ax2.set_xticks([0, 0.43, 0.60, 0.85])
    ax2.set_xticklabels(["0", "0.43", "0.60", "0.85"])
    ax2.set_xlabel("Effort $e$")
    ax2.set_ylabel("Expected payoff $U(e; w)$")
    ax2.set_title("Worker Payoff $U(e; w)$ & Optimal Effort Peaks")
    style_axes(ax2)

    out_path = os.path.join(OUT_DIR, "fig_worker_effort_choice.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# FIGURE 0B: Worker Indifference Curves U(e; w) = const & Best-Response e*(w)
#   1-period exact parameters: w_R = 5, q = 1.0, c_0 = 4.0 (a = 4)
#   Shows C-shaped indifference curves vertical right where they cut e*(w),
#   plus vertical line at w = 15 kissing U = U* at e* = 0.60 (link to Slide 11!)
# ===========================================================================
def make_fig_worker_indifference():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.96, bottom=0.13, top=0.90)

    w_R = 5.0
    q = 1.0
    c0 = 4.0
    a = c0 / q  # 4.0

    def U_at_opt(w):
        e = 1.0 - a / (w - w_R)
        return w - c0 * np.log(1.0 / (1.0 - e)) - q * (1.0 - e) * (w - w_R)

    def w_iso(e, Ubar):
        num = Ubar + c0 * np.log(1.0 / (1.0 - e)) - q * (1.0 - e) * w_R
        den = 1.0 - q * (1.0 - e)
        return num / den

    # Best-response curve e*(w) = 1 - 4/(w - 5)
    w_br = np.linspace(9.0, 29.0, 400)
    e_br = 1.0 - a / (w_br - w_R)
    ax.plot(w_br, e_br, color=NAVY, lw=2.4, zorder=5)

    # Three representative C-shaped indifference curves tangent vertically at w = 12, 15, 20
    e_iso = np.linspace(0.12, 0.985, 800)
    curves = [
        (12.0, GREEN, "--", 1.7, r"$U_1$ ($w=12$)"),
        (15.0, RUST,  "-",  2.3, r"$U^*$ ($w=15$)"),
        (20.0, SLATE, "--", 1.6, r"$U_3$ ($w=20$)"),
    ]
    for w_tan, col, ls, lw, _ in curves:
        Ubar = U_at_opt(w_tan)
        w_vals = w_iso(e_iso, Ubar)
        mask = w_vals <= 29.5
        ax.plot(w_vals[mask], e_iso[mask], color=col, lw=lw, ls=ls, zorder=4)
        e_tan = 1.0 - a / (w_tan - w_R)
        ax.scatter([w_tan], [e_tan], color=AMBER if w_tan == 15.0 else col,
                   s=64 if w_tan == 15.0 else 48, zorder=7, edgecolor="white", lw=1.1)

    # Vertical wage line at w = 15 (showing worker walking up w=15 to kiss U* at e*=0.60)
    ax.axvline(15.0, color=AMBER, ls=":", lw=1.6, zorder=3)
    ax.annotate(
        "", xy=(15.0, 0.56), xytext=(15.0, 0.14),
        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.7, mutation_scale=11),
        zorder=6
    )
    ax.annotate(
        "Fix $w=15$:\nclimb to kiss\n$U^*$ vertically",
        xy=(14.8, 0.33), xytext=(4.8, 0.33),
        color=AMBER, fontsize=8.4, fontweight="bold", ha="center", va="center",
        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.3, ls="--", mutation_scale=10),
        bbox=dict(boxstyle="round,pad=0.3", fc="#fdfdfb", ec=AMBER, lw=0.8, alpha=0.95),
        zorder=8
    )

    # Clean direct labels
    ax.text(11.3, 0.45, r"$e^*(12)$", color=GREEN, fontsize=8.5, fontweight="bold", ha="right")
    ax.text(11.6, 0.66, r"$e^*(15)=0.60$", color=NAVY, fontsize=8.9, fontweight="bold", ha="right", va="bottom")
    ax.annotate(
        "", xy=(14.6, 0.61), xytext=(11.8, 0.66),
        arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1, mutation_scale=9),
        zorder=6
    )
    ax.text(28.5, 1.0 - a / (28.5 - 5.0) - 0.035, r"BRF $e^*(w)$", color=NAVY, fontsize=9.4, fontweight="bold", ha="right", va="top")

    ax.text(19.0, 0.27, r"$U = U^*$", color=RUST, fontsize=9.3, fontweight="bold", ha="left")
    ax.text(24.0, 0.52, r"Higher $U \to$", color=RUST, fontsize=8.8, fontweight="bold", ha="left")
    ax.text(20.6, 0.89, r"$U_3$", color=SLATE, fontsize=8.8, fontweight="bold", ha="left")
    ax.text(13.1, 0.84, r"$U_1$", color=GREEN, fontsize=8.8, fontweight="bold", ha="right")

    ax.set_xlim(0, 29.5)
    ax.set_ylim(0, 1.00)
    ax.set_xticks([0, 9, 12, 15, 20, 25])
    ax.set_xticklabels(["0", "9", "12", "15", "20", "25"])
    ax.set_yticks([0, 0.3, 0.60, 0.90])
    ax.set_yticklabels(["0", "0.3", "0.60", "0.9"])
    ax.set_xlabel("Wage $w$ (dollars/hour)")
    ax.set_ylabel("Effort per hour $e$")
    ax.set_title("Worker Indifference Curves & Best-Response Curve $e^*(w)$")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_worker_indifference.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path}")


# ===========================================================================
# FIGURE 1B: BH Fig. 11.3 — Complete vs. Incomplete Contracts in (w, e) Space
#   1-period exact parameters: w_R = 5, q = 1.0, c_0 = 4.0 (a = 4)
#   U(e; w) = w - 4 ln(1/(1-e)) - (1-e)(w - 5)
#   Incomplete eq E* = (15, 0.60), Complete tangency C* on U* ~= (16.86, 0.86)
# ===========================================================================
def make_fig_complete_vs_incomplete():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.96, bottom=0.13, top=0.90)

    w_R = 5.0
    q = 1.0
    c0 = 4.0
    a = c0 / q  # 4.0

    def w_iso(e, Ubar):
        num = Ubar + c0 * np.log(1.0 / (1.0 - e)) - q * (1.0 - e) * w_R
        den = 1.0 - q * (1.0 - e)
        return num / den

    U_star = 15.0 - c0 * np.log(1.0 / 0.40) - q * 0.40 * (15.0 - w_R)

    # Best-response curve e*(w) = 1 - 4/(w - 5)
    w_br = np.linspace(9.0, 29.0, 400)
    e_br = 1.0 - a / (w_br - w_R)
    ax.plot(w_br, e_br, color=NAVY, lw=2.3, zorder=4)

    # Worker iso-value curves (C-shaped, vertical where they cross e*(w))
    e_iso = np.linspace(0.14, 0.985, 800)
    w_ustar = w_iso(e_iso, U_star)
    w_ulow = w_iso(e_iso, U_star - 1.55)
    w_uhigh = w_iso(e_iso, U_star + 1.45)

    ax.plot(w_ulow[w_ulow <= 29.5], e_iso[w_ulow <= 29.5], color=SLATE, lw=1.1, ls=":", alpha=0.65, zorder=2)
    ax.plot(w_ustar[w_ustar <= 29.5], e_iso[w_ustar <= 29.5], color=RUST, lw=2.2, zorder=5)
    ax.plot(w_uhigh[w_uhigh <= 29.5], e_iso[w_uhigh <= 29.5], color=RUST, lw=1.2, ls="--", alpha=0.65, zorder=3)

    # Firm isoprofit ray through E* (slope 0.60 / 15 = 0.04)
    slope_E = 0.60 / 15.0
    w_rayE = np.linspace(0.0, 25.5, 200)
    ax.plot(w_rayE, slope_E * w_rayE, color=AMBER, lw=2.0, zorder=4)

    # Find exact complete-contract tangency C* maximizing e / w_iso(e, U_star)
    e_fine = np.linspace(0.60, 0.985, 6000)
    w_fine = w_iso(e_fine, U_star)
    idx_C = np.argmax(e_fine / w_fine)
    e_C, w_C = float(e_fine[idx_C]), float(w_fine[idx_C])
    slope_C = e_C / w_C

    w_rayC = np.linspace(0.0, 19.8, 200)
    ax.plot(w_rayC, slope_C * w_rayC, color=GREEN, lw=2.0, ls="--", zorder=4)

    # Shaded Pareto-improving lens: e >= 0.60 where w_iso(e, U_star) <= e / slope_E
    w_ray_at_e = e_fine / slope_E
    mask_lens = w_fine <= w_ray_at_e
    ax.fill_betweenx(e_fine[mask_lens], w_fine[mask_lens], w_ray_at_e[mask_lens],
                     color=GREEN, alpha=0.18, zorder=3)

    # Key points E* and C*
    ax.scatter([15.0], [0.60], color=AMBER, s=68, zorder=7, edgecolor="white", lw=1.2)
    ax.scatter([w_C], [e_C], color=GREEN, s=68, zorder=7, edgecolor="white", lw=1.2)

    # Clean direct labels
    ax.text(14.3, 0.635, r"$E^*$", color=NAVY, fontsize=11.0, fontweight="bold", ha="right", va="bottom")
    ax.text(w_C - 0.9, e_C + 0.025, r"$C^*$ (complete)", color=GREEN, fontsize=9.0, fontweight="bold", ha="right", va="bottom")

    ax.text(28.5, 1.0 - a / (28.5 - 5.0) - 0.03, r"$e^*(w)$", color=NAVY, fontsize=9.5, fontweight="bold", ha="right", va="top")
    ax.text(18.7, 0.27, r"$U = U^*$", color=RUST, fontsize=9.2, fontweight="bold", ha="left")
    ax.text(23.2, 0.42, r"Higher $U \to$", color=RUST, fontsize=8.4, ha="left")

    # Label Pareto-improving lens with clean leader arrow
    ax.annotate(
        "Pareto-improving\nlens (both better off)",
        xy=(19.0, 0.84), xytext=(23.0, 0.59),
        color=GREEN, fontsize=8.5, fontweight="bold", ha="center",
        arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.4, mutation_scale=10),
        bbox=dict(boxstyle="round,pad=0.25", fc="#fdfdfb", ec=GREEN, lw=0.8, alpha=0.92),
        zorder=8
    )

    ax.text(5.2, 0.50, "Steeper ray\n(higher profit)", color=GREEN,
            fontsize=8.3, fontweight="bold", ha="center")

    ax.set_xlim(0, 29.5)
    ax.set_ylim(0, 1.02)
    ax.set_xticks([0, 9, 15, 25])
    ax.set_xticklabels(["0", "9", r"$w^*=15$", "25"])
    ax.set_yticks([0, 0.3, 0.60, 0.90])
    ax.set_yticklabels(["0", "0.3", r"$e^*=0.6$", "0.9"])
    ax.set_xlabel("Wage $w$ (dollars/hour)")
    ax.set_ylabel("Effort per hour $e$")
    ax.set_title("Incomplete ($E^*$) vs. Complete ($C^*$) Contracts (BH Fig. 11.3)")
    style_axes(ax)

    out_path = os.path.join(OUT_DIR, "fig_complete_vs_incomplete.png")
    fig.savefig(out_path)
    plt.close(fig)
    print(f"Saved {out_path} (C* = w={w_C:.2f}, e={e_C:.3f})")


if __name__ == "__main__":
    make_fig_worker_effort_choice()
    make_fig_worker_indifference()
    make_fig_efficiency_wage()
    make_fig_complete_vs_incomplete()
    make_fig_labor_discipline_ge()
    print("Generated all five unified 1-period Topic 8 figures cleanly.")
