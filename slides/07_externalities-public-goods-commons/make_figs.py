"""
Generate 6 publication-grade PNG figures for ECO 701 Lecture 07
(Externalities, Public Goods, and the Commons; N-Player Games).

Palette matches the ECO 701 Quarto Reveal.js theme:
  - Background: #fdfdfb
  - Navy (primary): #24325c
  - Amber (accent): #b8842a
  - Terracotta / Rust: #a04434
  - Forest Green: #2d6a4f
  - Slate / Muted: #5a6578
  - Gridlines: #e5e9f0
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

OUT_DIR = r"Y:\Hunter\eco701\slides\07_externalities-public-goods-commons\figs"
os.makedirs(OUT_DIR, exist_ok=True)


def style_axes(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(NAVY)
    ax.spines["bottom"].set_color(NAVY)
    ax.tick_params(colors=SLATE, length=3.5)
    ax.grid(True, color=GRID, linewidth=0.7, zorder=0)


# ===========================================================================
# FIGURE 1: Negative Externality & Pigouvian Tax
# ===========================================================================
def make_fig_externality_pigou():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.95, bottom=0.13, top=0.90)

    q = np.linspace(0, 7.2, 300)
    mb = 12.0 - q
    mcp = 2.0 + q
    mcs = 2.0 + 2.0 * q  # MD = q

    q0, p0 = 5.0, 7.0
    qe, pe = 10.0 / 3.0, 26.0 / 3.0
    mcp_e = 2.0 + qe  # 16/3

    ax.plot(q, mb, color=NAVY, lw=2.3, zorder=3)
    ax.plot(q, mcp, color=SLATE, lw=2.1, zorder=3)
    ax.plot(q, mcs, color=RUST, lw=2.3, zorder=3)

    # Shaded DWL triangle between qe and q0
    q_dwl = np.linspace(qe, q0, 120)
    ax.fill_between(q_dwl, 12.0 - q_dwl, 2.0 + 2.0 * q_dwl,
                    color=RUST, alpha=0.18, zorder=2)

    # Pigouvian tax wedge at qe
    ax.annotate(
        "", xy=(qe, pe), xytext=(qe, mcp_e),
        arrowprops=dict(arrowstyle="<->", color=AMBER, lw=2.1),
        zorder=5
    )
    ax.text(qe - 0.16, 6.15, r"$t^*$",
            color=AMBER, fontsize=11.0, fontweight="bold", ha="right", va="center")

    # Dashed drop lines
    ax.plot([qe, qe], [0, pe], color=GREEN, ls="--", lw=1.1, zorder=2)
    ax.plot([0, qe], [pe, pe], color=GREEN, ls="--", lw=1.1, zorder=2)
    ax.plot([q0, q0], [0, p0], color=NAVY, ls=":", lw=1.1, zorder=2)
    ax.plot([0, q0], [p0, p0], color=NAVY, ls=":", lw=1.1, zorder=2)

    # Points
    ax.scatter([q0], [p0], color=RUST, s=55, zorder=6, edgecolor="white", lw=1.1)
    ax.scatter([qe], [pe], color=GREEN, s=60, zorder=6, edgecolor="white", lw=1.1)

    ax.text(q0 + 0.28, p0, r"$E$", color=RUST, fontsize=11.0, fontweight="bold", ha="left", va="center")
    ax.text(qe, pe + 0.55, r"$E^*$", color=GREEN, fontsize=11.0, fontweight="bold", ha="center", va="bottom")
    ax.text(4.42, 9.05, "DWL", color=RUST, fontsize=10, fontweight="bold", ha="center")

    # Direct curve labels
    ax.text(7.05, 12.0 - 7.05 - 0.85, r"$D = PMB = SMB$", color=NAVY, fontsize=9.8, fontweight="bold", ha="right", va="top")
    ax.text(7.05, 2.0 + 7.05 + 0.50, r"$PMC$", color=SLATE, fontsize=10.2, fontweight="bold", ha="right")
    ax.text(5.45, 2.0 + 2.0 * 5.45 + 0.35, r"$SMC = PMC + MEC$", color=RUST, fontsize=9.6, fontweight="bold", ha="right")

    ax.set_xlim(0, 7.4)
    ax.set_ylim(0, 14.2)
    ax.set_xticks([qe, q0])
    ax.set_xticklabels([r"$Q^e$", r"$Q^0$"], fontsize=10, color=NAVY)
    ax.set_yticks([p0, pe])
    ax.set_yticklabels([r"$P^0$", r"$P^e$"], fontsize=10, color=NAVY)
    ax.set_xlabel("Quantity $Q$")
    ax.set_ylabel("Price / Marginal Cost ($)")
    ax.set_title("Negative Externality and the Pigouvian Tax Wedge")
    style_axes(ax)

    fig.savefig(os.path.join(OUT_DIR, "fig_externality_pigou.png"))
    plt.close(fig)


# ===========================================================================
# FIGURE 1B: Positive Externality & Pigouvian Subsidy
# ===========================================================================
def make_fig_positive_externality():
    fig, ax = plt.subplots(figsize=(6.4, 4.7))
    fig.subplots_adjust(left=0.12, right=0.95, bottom=0.13, top=0.90)

    q = np.linspace(0, 7.2, 300)
    smc = 2.0 + q          # S = PMC = SMC
    pmb = 10.0 - q         # D = PMB
    smb = 13.0 - q         # SMB = PMB + MEB (MEB = 3)

    q0, p0 = 4.0, 6.0
    qe, pe = 5.5, 7.5
    pmb_e = 10.0 - qe      # 4.5

    ax.plot(q, smc, color=SLATE, lw=2.2, zorder=3)
    ax.plot(q, pmb, color=NAVY, lw=2.3, zorder=3)
    ax.plot(q, smb, color=GREEN, lw=2.3, zorder=3)

    # Shaded DWL triangle (under-provision) between q0 and qe
    q_dwl = np.linspace(q0, qe, 120)
    ax.fill_between(q_dwl, 2.0 + q_dwl, 13.0 - q_dwl,
                    color=GREEN, alpha=0.18, zorder=2)

    # Pigouvian subsidy wedge s* at qe
    ax.annotate(
        "", xy=(qe, pe), xytext=(qe, pmb_e),
        arrowprops=dict(arrowstyle="<->", color=AMBER, lw=2.1),
        zorder=5
    )
    ax.text(qe + 0.16, 0.5 * (pe + pmb_e) - 0.15, r"$s^*$",
            color=AMBER, fontsize=11.0, fontweight="bold", ha="left", va="center")

    # Dashed drop lines
    ax.plot([qe, qe], [0, pe], color=GREEN, ls="--", lw=1.1, zorder=2)
    ax.plot([0, qe], [pe, pe], color=GREEN, ls="--", lw=1.1, zorder=2)
    ax.plot([q0, q0], [0, p0], color=NAVY, ls=":", lw=1.1, zorder=2)
    ax.plot([0, q0], [p0, p0], color=NAVY, ls=":", lw=1.1, zorder=2)

    # Points
    ax.scatter([q0], [p0], color=RUST, s=55, zorder=6, edgecolor="white", lw=1.1)
    ax.scatter([qe], [pe], color=GREEN, s=60, zorder=6, edgecolor="white", lw=1.1)

    ax.text(q0 - 0.28, p0, r"$E$", color=RUST, fontsize=11.0, fontweight="bold", ha="right", va="center")
    ax.text(qe, pe + 0.55, r"$E^*$", color=GREEN, fontsize=11.0, fontweight="bold", ha="center", va="bottom")
    ax.text(4.55, 7.45, "DWL", color=GREEN, fontsize=10, fontweight="bold", ha="center")

    # Direct curve labels
    ax.text(7.05, 2.0 + 7.05 + 0.45, r"$S = PMC = SMC$", color=SLATE, fontsize=9.8, fontweight="bold", ha="right")
    ax.text(1.45, 13.0 - 1.45 + 0.55, r"$SMB = PMB + MEB$", color=GREEN, fontsize=9.6, fontweight="bold", ha="left")
    ax.text(7.05, 10.0 - 7.05 - 0.55, r"$D = PMB$", color=NAVY, fontsize=10.0, fontweight="bold", ha="right", va="top")

    ax.set_xlim(0, 7.4)
    ax.set_ylim(0, 14.0)
    ax.set_xticks([q0, qe])
    ax.set_xticklabels([r"$Q^0$", r"$Q^e$"], fontsize=10, color=NAVY)
    ax.set_yticks([p0, pe])
    ax.set_yticklabels([r"$P^0$", r"$P^e$"], fontsize=10, color=NAVY)
    ax.set_xlabel("Quantity $Q$")
    ax.set_ylabel("Price / Marginal Benefit ($)")
    ax.set_title("Positive Externality and the Pigouvian Subsidy Wedge")
    style_axes(ax)

    fig.savefig(os.path.join(OUT_DIR, "fig_positive_externality.png"))
    plt.close(fig)


# ===========================================================================
# FIGURE 2: Coase (1960) Rancher & Wheat Farmer (Conning DevII24 numbers)
#   Pi_R(x) = 4x - 0.5 x^2,   Pi_W(x) = 8 - 0.5 x^2
#   x^0 = 4, x^e = 2, DWL = 4
# ===========================================================================
def make_fig_coase_rancher_farmer():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.5))
    fig.subplots_adjust(left=0.065, right=0.97, bottom=0.14, top=0.88, wspace=0.26)

    x = np.linspace(0, 5.2, 300)
    pi_r = 4.0 * x - 0.5 * x**2
    pi_w = 8.0 - 0.5 * x**2
    pi_tot = pi_r + pi_w

    # ---- Left panel: Total Profits (coaseplot1) ----
    ax1.plot(x, pi_r, color=NAVY, lw=2.2, zorder=3)
    ax1.plot(x, np.maximum(pi_w, -1.0), color=GREEN, lw=2.2, zorder=3)
    ax1.plot(x, pi_tot, color=AMBER, lw=2.6, zorder=4)

    ax1.axvline(2.0, color=GREEN, ls="--", lw=1.0, alpha=0.8, zorder=2)
    ax1.axvline(4.0, color=RUST, ls=":", lw=1.1, alpha=0.85, zorder=2)

    ax1.scatter([2.0, 2.0], [12.0, 6.0], color=[AMBER, NAVY], s=50, zorder=6, edgecolor="white", lw=1.0)
    ax1.scatter([4.0, 4.0], [8.0, 0.0], color=[RUST, GREEN], s=50, zorder=6, edgecolor="white", lw=1.0)

    ax1.hlines(8.0, 0, 4.0, color=SLATE, ls=":", lw=0.9, alpha=0.7)
    ax1.annotate(
        "", xy=(2.0, 11.85), xytext=(2.0, 8.15),
        arrowprops=dict(arrowstyle="<->", color=RUST, lw=1.7),
        zorder=5
    )
    ax1.text(2.15, 10.0, "Gains = 4", color=RUST, fontsize=9.2, fontweight="bold", va="center")

    ax1.text(3.10, 11.75, r"Joint $\Pi_R + \Pi_W$", color=AMBER, fontsize=9.5, fontweight="bold")
    ax1.text(4.15, 8.2, r"$\Pi_R(x)$", color=NAVY, fontsize=9.5, fontweight="bold")
    ax1.text(0.25, 6.9, r"$\Pi_W(x)$", color=GREEN, fontsize=9.5, fontweight="bold")

    ax1.set_xlim(0, 5.2)
    ax1.set_ylim(-0.6, 13.8)
    ax1.set_xticks([0, 1, 2, 3, 4, 5])
    ax1.set_xticklabels(["0", "1", r"$x^e=2$", "3", r"$x^0=4$", "5"])
    ax1.set_xlabel("Herd size $x$ (head of cattle)")
    ax1.set_ylabel("Total Profit ($)")
    ax1.set_title("Total Profits: Private vs. Joint Optimum")
    style_axes(ax1)

    # ---- Right panel: Standard Externality View (SMB = PMB = 4, PMC = x, SMC = 2x) ----
    xm = np.linspace(0, 5.0, 300)
    smb = np.full_like(xm, 4.0)
    pmc = xm
    smc = 2.0 * xm  # PMC + MEC = x + x

    ax2.plot(xm, smb, color=NAVY, lw=2.3, zorder=3)
    ax2.plot(xm, pmc, color=SLATE, lw=2.1, zorder=3)
    ax2.plot(xm, smc, color=RUST, lw=2.3, zorder=3)

    # Lightly shaded Ban DWL triangle between x = 0 and x^e = 2 (area = 0.5 * 2 * 4 = 4)
    x_ban = np.linspace(0.0, 2.0, 120)
    ax2.fill_between(x_ban, 2.0 * x_ban, 4.0, color=NAVY, alpha=0.10, zorder=2)

    # Shaded over-grazing DWL triangle between x^e = 2 and x^0 = 4 (area = 0.5 * 2 * 4 = 4)
    x_dwl = np.linspace(2.0, 4.0, 120)
    ax2.fill_between(x_dwl, 4.0, 2.0 * x_dwl, color=RUST, alpha=0.18, zorder=2)

    # Pigouvian tax wedge t* = MEC(2) = 2 between SMC(2)=4 and PMC(2)=2
    ax2.annotate(
        "", xy=(2.0, 3.92), xytext=(2.0, 2.08),
        arrowprops=dict(arrowstyle="<->", color=AMBER, lw=2.1),
        zorder=5
    )
    ax2.text(2.14, 3.18, r"$t^* = 2$", color=AMBER, fontsize=10.0,
             fontweight="bold", ha="left", va="center")

    # Drop lines
    ax2.plot([2.0, 2.0], [0, 2.0], color=GREEN, ls="--", lw=1.1, zorder=2)
    ax2.plot([0, 2.0], [2.0, 2.0], color=SLATE, ls=":", lw=1.0, zorder=2)
    ax2.plot([4.0, 4.0], [0, 4.0], color=NAVY, ls=":", lw=1.1, zorder=2)

    # Equilibrium points
    ax2.scatter([2.0], [4.0], color=GREEN, s=60, zorder=6, edgecolor="white", lw=1.1)
    ax2.scatter([4.0], [4.0], color=RUST, s=55, zorder=6, edgecolor="white", lw=1.1)

    ax2.text(1.82, 4.42, r"$E^*$", color=GREEN, fontsize=10.5, fontweight="bold", ha="center", va="bottom")
    ax2.text(4.14, 3.55, r"$E$", color=RUST, fontsize=10.5, fontweight="bold", ha="left", va="top")
    ax2.text(0.58, 2.95, "Ban\nDWL = 4", color=NAVY, fontsize=8.8, fontweight="bold", ha="center", va="center")
    ax2.text(3.35, 5.25, "DWL = 4", color=RUST, fontsize=9.8, fontweight="bold", ha="center", va="center")

    # Direct curve labels
    ax2.text(0.14, 4.25, r"$SMB = PMB = 4$", color=NAVY, fontsize=9.2, fontweight="bold", ha="left", va="bottom")
    ax2.text(4.90, 5.20, r"$PMC = x$", color=SLATE, fontsize=9.4, fontweight="bold", ha="right", va="bottom")
    ax2.text(3.60, 8.15, r"$SMC = PMC + MEC = 2x$", color=RUST, fontsize=9.2, fontweight="bold", ha="right", va="bottom")

    ax2.set_xlim(0, 5.0)
    ax2.set_ylim(0, 9.5)
    ax2.set_xticks([0, 1, 2, 3, 4, 5])
    ax2.set_xticklabels(["0", "1", r"$x^e=2$", "3", r"$x^0=4$", "5"])
    ax2.set_yticks([0, 2, 4, 6, 8])
    ax2.set_xlabel("Herd size $x$ (head of cattle)")
    ax2.set_ylabel("Price / Marginal Cost ($)")
    ax2.set_title("Marginal View: Private vs. Social Marginal Cost")
    style_axes(ax2)

    fig.savefig(os.path.join(OUT_DIR, "fig_coase_rancher_farmer.png"))
    plt.close(fig)


# ===========================================================================
# FIGURE 3: Coase & Emergence of a Land Market (Open Frontier vs. Congestion)
# ===========================================================================
def make_fig_coase_land_market():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.4))
    fig.subplots_adjust(left=0.065, right=0.96, bottom=0.15, top=0.87, wspace=0.25)

    Tbar = 10.0
    t = np.linspace(0.35, Tbar - 0.35, 400)

    # ---- Left Panel: Open Frontier (Abundant Land) ----
    c_clear = 2.5
    mvp_a_ab = 4.0 / np.sqrt(t)
    mvp_b_ab = 4.0 / np.sqrt(Tbar - t)
    t_star_ab = (4.0 / c_clear) ** 2  # 2.56

    ax1.plot(t, mvp_a_ab, color=NAVY, lw=2.2, zorder=3)
    ax1.plot(t, mvp_b_ab, color=GREEN, lw=2.2, zorder=3)
    ax1.axhline(c_clear, color=SLATE, ls="--", lw=1.6, zorder=2)

    ax1.axvspan(t_star_ab, Tbar - t_star_ab, color=AMBER, alpha=0.10, zorder=1)
    ax1.text(5.0, 5.05, "Unused\nfrontier", color=AMBER, fontsize=9.2, fontweight="bold", ha="center", va="center")

    ax1.scatter([t_star_ab, Tbar - t_star_ab], [c_clear, c_clear],
                color=[NAVY, GREEN], s=55, zorder=6, edgecolor="white", lw=1.0)
    ax1.plot([t_star_ab, t_star_ab], [0, c_clear], color=NAVY, ls=":", lw=1.1)
    ax1.plot([Tbar - t_star_ab, Tbar - t_star_ab], [0, c_clear], color=GREEN, ls=":", lw=1.1)

    ax1.text(1.0, 5.7, r"$P\cdot F_T^A$", color=NAVY, fontsize=9.8, fontweight="bold")
    ax1.text(9.0, 5.7, r"$P\cdot F_T^B$", color=GREEN, fontsize=9.8, fontweight="bold", ha="right")
    ax1.text(5.0, 2.75, r"Clearing cost $c$ (zero land rent)", color=SLATE, fontsize=8.6,
             ha="center", bbox=dict(boxstyle="round,pad=0.15", fc=BG, ec="none", alpha=0.8))

    ax1.set_xlim(0, Tbar)
    ax1.set_ylim(0, 6.8)
    ax1.set_xticks([0, t_star_ab, Tbar - t_star_ab, Tbar])
    ax1.set_xticklabels(["0", r"$T_A^*$", r"$\bar{T}-T_B^*$", r"$\bar{T}=10$"])
    ax1.set_xlabel(r"Farmer A's land $T_A \rightarrow$   ($\leftarrow T_B = \bar{T} - T_A$)")
    ax1.set_ylabel("Marginal Value Product ($/acre)")
    ax1.set_title("Open Frontier: Abundant Land (No Congestion)")
    style_axes(ax1)

    # ---- Right Panel: Land Scarcity / Congestion ----
    c_sc = 1.6
    mvp_a_sc = 6.0 / np.sqrt(t)
    mvp_b_sc = 6.0 / np.sqrt(Tbar - t)
    te = 5.0
    re = 6.0 / np.sqrt(te)
    t0 = 8.0

    ax2.plot(t, mvp_a_sc, color=NAVY, lw=2.2, zorder=3)
    ax2.plot(t, mvp_b_sc, color=GREEN, lw=2.2, zorder=3)
    ax2.axhline(c_sc, color=SLATE, ls="--", lw=1.3, zorder=2)
    ax2.axhline(re, color=AMBER, ls=":", lw=1.3, zorder=2)

    t_dwl = np.linspace(te, t0, 120)
    ax2.fill_between(t_dwl, 6.0 / np.sqrt(t_dwl), 6.0 / np.sqrt(Tbar - t_dwl),
                     color=RUST, alpha=0.20, zorder=2)

    ax2.axvline(t0, color=RUST, ls="--", lw=1.2, zorder=2)
    ax2.plot([te, te], [0, re], color=AMBER, ls=":", lw=1.2, zorder=2)

    ax2.scatter([te], [re], color=AMBER, s=60, zorder=6, edgecolor="white", lw=1.1)
    ax2.scatter([t0, t0], [6.0 / np.sqrt(t0), 6.0 / np.sqrt(Tbar - t0)],
                color=[NAVY, GREEN], s=48, zorder=6, edgecolor="white", lw=1.0)

    ax2.text(6.95, 2.90, "DWL", color=RUST, fontsize=9.8, fontweight="bold", ha="center")
    ax2.text(5.0, 3.65, r"$E^*$ ($r^* > c$)", color=AMBER, fontsize=9.2, fontweight="bold", ha="center")
    ax2.text(1.3, 6.0, r"$P\cdot F_T^A$", color=NAVY, fontsize=9.8, fontweight="bold")
    ax2.text(8.9, 6.0, r"$P\cdot F_T^B$", color=GREEN, fontsize=9.8, fontweight="bold", ha="right")
    ax2.text(0.25, c_sc - 0.38, r"Clearing cost $c$", color=SLATE, fontsize=8.5)

    ax2.set_xlim(0, Tbar)
    ax2.set_ylim(0, 6.8)
    ax2.set_xticks([0, te, t0, Tbar])
    ax2.set_xticklabels(["0", r"$T^e=5$", r"$T_0=8$", r"$\bar{T}=10$"])
    ax2.set_xlabel(r"Farmer A's land $T_A \rightarrow$   ($\leftarrow T_B = \bar{T} - T_A$)")
    ax2.set_ylabel("Marginal Value Product ($/acre)")
    ax2.set_title("Land Scarcity: Customary Claim vs. Rental Market")
    style_axes(ax2)

    fig.savefig(os.path.join(OUT_DIR, "fig_coase_land_market.png"))
    plt.close(fig)


# ===========================================================================
# FIGURE 4: Private Good (Horizontal) vs. Public Good (Vertical Summation)
# ===========================================================================
def make_fig_public_good_vertical():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.5))
    fig.subplots_adjust(left=0.065, right=0.97, bottom=0.14, top=0.88, wspace=0.26)

    # ---- Left Panel: Private Good (Horizontal Summation) ----
    q1 = np.linspace(0, 8, 200)
    q2 = np.linspace(0, 6, 200)
    # Monotonic kinked path: (0,8) -> (2,6) -> (14,0)
    q_sum = np.array([0.0, 2.0, 14.0])
    p_sum = np.array([8.0, 6.0, 0.0])

    ax1.plot(q1, 8.0 - q1, color=NAVY, lw=1.9, ls="--", zorder=3)
    ax1.plot(q2, 6.0 - q2, color=GREEN, lw=1.9, ls="--", zorder=3)
    ax1.plot(q_sum, p_sum, color=AMBER, lw=2.6, zorder=4)
    ax1.axhline(3.0, color=RUST, lw=2.0, zorder=3)

    ax1.scatter([3.0, 5.0, 8.0], [3.0, 3.0, 3.0], color=[GREEN, NAVY, AMBER],
                s=52, zorder=6, edgecolor="white", lw=1.0)
    for xv, col in [(3.0, GREEN), (5.0, NAVY), (8.0, AMBER)]:
        ax1.plot([xv, xv], [0, 3.0], color=col, ls=":", lw=1.1)

    ax1.text(0.55, 5.2, r"$D_B$", color=GREEN, fontsize=9.8, fontweight="bold")
    ax1.text(2.4, 5.8, r"$D_A$", color=NAVY, fontsize=9.8, fontweight="bold")
    ax1.text(8.8, 3.7, r"$D_A + D_B$ (horizontal)", color=AMBER, fontsize=9.2, fontweight="bold")
    ax1.text(13.6, 3.25, r"$MC = 3$", color=RUST, fontsize=9.5, fontweight="bold", ha="right")

    ax1.set_xlim(0, 14.2)
    ax1.set_ylim(0, 9.2)
    ax1.set_xticks([3, 5, 8, 14])
    ax1.set_xticklabels([r"$q_B=3$", r"$q_A=5$", r"$Q^*=8$", "14"])
    ax1.set_xlabel("Private Good Quantity $q, Q$")
    ax1.set_ylabel("Price / Marginal Benefit ($)")
    ax1.set_title("Private Good: Sum Quantities Horizontally")
    style_axes(ax1)

    # ---- Right Panel: Public Good (Vertical Summation — Samuelson) ----
    g_sum = np.array([0.0, 6.0, 8.0])
    mb_sum = np.array([14.0, 2.0, 0.0])

    ax2.plot(q1, 8.0 - q1, color=NAVY, lw=1.9, ls="--", zorder=3)
    ax2.plot(q2, 6.0 - q2, color=GREEN, lw=1.9, ls="--", zorder=3)
    ax2.plot(g_sum, mb_sum, color=AMBER, lw=2.6, zorder=4)
    ax2.axhline(5.0, color=RUST, lw=2.0, zorder=3)

    g_n, g_star = 3.0, 4.5
    g_dwl = np.linspace(g_n, g_star, 120)
    ax2.fill_between(g_dwl, 5.0, 14.0 - 2.0 * g_dwl, color=RUST, alpha=0.18, zorder=2)

    ax2.scatter([g_n, g_star], [5.0, 5.0], color=[RUST, AMBER], s=58, zorder=6, edgecolor="white", lw=1.1)
    ax2.plot([g_n, g_n], [0, 5.0], color=RUST, ls=":", lw=1.1)
    ax2.plot([g_star, g_star], [0, 5.0], color=AMBER, ls="--", lw=1.2)

    ax2.text(3.55, 5.9, "DWL", color=RUST, fontsize=9.5, fontweight="bold", ha="center")
    ax2.text(1.1, 12.6, r"$\sum MB_i$ (vertical)", color=AMBER, fontsize=9.5, fontweight="bold")
    ax2.text(0.5, 7.6, r"$MB_A$", color=NAVY, fontsize=9.5, fontweight="bold")
    ax2.text(0.5, 5.55, r"$MB_B$", color=GREEN, fontsize=9.5, fontweight="bold")
    ax2.text(8.1, 5.3, r"$MC = 5$", color=RUST, fontsize=9.5, fontweight="bold", ha="right")

    ax2.set_xlim(0, 8.4)
    ax2.set_ylim(0, 15.0)
    ax2.set_xticks([g_n, g_star, 6, 8])
    ax2.set_xticklabels([r"$G^N=3$", r"$G^*=4.5$", "6", "8"])
    ax2.set_xlabel("Public Good Quantity $G$")
    ax2.set_ylabel("Marginal Valuation / Cost ($)")
    ax2.set_title("Public Good: Sum Valuations Vertically (Samuelson)")
    style_axes(ax2)

    fig.savefig(os.path.join(OUT_DIR, "fig_public_good_vertical.png"))
    plt.close(fig)


# ===========================================================================
# FIGURE 5: N-Player Static Commons (2-Player Best Responses + Rent Dissipation)
# ===========================================================================
def make_fig_commons_n_players():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.5))
    fig.subplots_adjust(left=0.065, right=0.93, bottom=0.14, top=0.88, wspace=0.28)

    # ---- Left Panel: 2-Player Best Responses & Pareto Lens ----
    e = np.linspace(0, 8.5, 300)
    ax1.plot(e, 12.0 - 2.0 * e, color=NAVY, lw=2.2, zorder=3)
    ax1.plot(e, 6.0 - 0.5 * e, color=GREEN, lw=2.2, zorder=3)

    e_arc = np.linspace(1.6, 6.5, 300)
    ax1.plot(e_arc, 12.0 - e_arc - 16.0 / e_arc, color=NAVY, ls="--", lw=1.2, alpha=0.65, zorder=2)
    ax1.plot(12.0 - e_arc - 16.0 / e_arc, e_arc, color=GREEN, ls="--", lw=1.2, alpha=0.65, zorder=2)

    t_fill = np.linspace(2.0, 4.0, 200)
    upper = 12.0 - t_fill - 16.0 / t_fill
    lower = 0.5 * ((12.0 - t_fill) - np.sqrt((12.0 - t_fill)**2 - 64.0))
    ax1.fill_between(t_fill, lower, upper, color=AMBER, alpha=0.22, zorder=2)

    ax1.scatter([4.0], [4.0], color=RUST, s=62, zorder=6, edgecolor="white", lw=1.1)
    ax1.scatter([3.0], [3.0], color=AMBER, s=62, zorder=6, edgecolor="white", lw=1.1)

    ax1.text(4.22, 4.22, r"Nash $N=(4,4)$", color=RUST, fontsize=9.3, fontweight="bold")
    ax1.text(2.85, 2.25, r"$E^*=(3,3)$", color=AMBER, fontsize=9.3, fontweight="bold", ha="center")
    ax1.text(5.45, 1.55, r"$e_1^{BR}(e_2)$", color=NAVY, fontsize=9.5, fontweight="bold")
    ax1.text(6.7, 3.05, r"$e_2^{BR}(e_1)$", color=GREEN, fontsize=9.5, fontweight="bold")

    ax1.set_xlim(0, 8.2)
    ax1.set_ylim(0, 8.2)
    ax1.set_xlabel("Player 1 effort $e_1$")
    ax1.set_ylabel("Player 2 effort $e_2$")
    ax1.set_title("2-Player Commons: Best Responses & Pareto Lens")
    style_axes(ax1)

    # ---- Right Panel: N-Player Rent Dissipation ----
    N = np.arange(1, 21)
    rent_pct = 100.0 * (4.0 * N) / ((N + 1.0) ** 2)
    effort_ratio = (2.0 * N) / (N + 1.0)

    ax2.plot(N, rent_pct, color=RUST, lw=2.4, marker="o", markersize=4.2, zorder=4)
    ax2.fill_between(N, 0, rent_pct, color=RUST, alpha=0.09, zorder=2)

    ax2_r = ax2.twinx()
    ax2_r.plot(N, effort_ratio, color=NAVY, lw=2.2, ls="--", marker="s", markersize=3.8, zorder=4)
    ax2_r.spines["top"].set_visible(False)
    ax2_r.spines["right"].set_color(NAVY)
    ax2_r.set_ylabel(r"Total Effort $E^N / E^*$", color=NAVY)
    ax2_r.tick_params(axis="y", colors=NAVY)
    ax2_r.set_ylim(0.8, 2.15)
    ax2_r.axhline(2.0, color=NAVY, ls=":", lw=1.0, alpha=0.5)

    ax2.text(7.2, 48.0, "Rent captured (% of first-best)", color=RUST, fontsize=9.0, fontweight="bold")
    ax2.text(9.0, 93.0, r"Effort $E^N / E^* \to 2$ (open access)", color=NAVY, fontsize=9.0, fontweight="bold")

    ax2.set_xlim(0.7, 20.3)
    ax2.set_ylim(0, 108)
    ax2.set_xticks([1, 2, 5, 10, 15, 20])
    ax2.set_xlabel("Number of users $N$")
    ax2.set_ylabel("Aggregate Rent (% of $R^*$)", color=RUST)
    ax2.tick_params(axis="y", colors=RUST)
    ax2.set_title(r"Tragedy Scales with $N$: Complete Rent Dissipation")
    style_axes(ax2)

    fig.savefig(os.path.join(OUT_DIR, "fig_commons_n_players.png"))
    plt.close(fig)


# ===========================================================================
# FIGURE 6: AI Model Collapse as an Information Commons (Shumailov et al. 2024)
# ===========================================================================
def make_fig_ai_model_collapse():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.4))
    fig.subplots_adjust(left=0.065, right=0.97, bottom=0.14, top=0.87, wspace=0.26)

    rng = np.random.default_rng(701)
    M = 16
    n_gens = 20
    n_trials = 800

    var_pure = np.zeros((n_trials, n_gens + 1))
    var_mixed = np.zeros((n_trials, n_gens + 1))

    for tr in range(n_trials):
        mu, sd = 0.0, 1.0
        var_pure[tr, 0] = 1.0
        for g in range(1, n_gens + 1):
            samp = rng.normal(mu, max(sd, 1e-6), size=M)
            mu = float(np.mean(samp))
            sd = float(np.std(samp, ddof=0))
            var_pure[tr, g] = sd ** 2

        mu_m, sd_m = 0.0, 1.0
        var_mixed[tr, 0] = 1.0
        m_hum = 4
        m_syn = M - m_hum
        for g in range(1, n_gens + 1):
            s_hum = rng.normal(0.0, 1.0, size=m_hum)
            s_syn = rng.normal(mu_m, max(sd_m, 1e-6), size=m_syn)
            samp_m = np.concatenate([s_hum, s_syn])
            mu_m = float(np.mean(samp_m))
            sd_m = float(np.std(samp_m, ddof=0))
            var_mixed[tr, g] = sd_m ** 2

    # ---- Left Panel: Theoretical Expected Variance Collapse & Tail Loss ----
    x = np.linspace(-3.5, 3.5, 400)
    def gauss(xv, m, s):
        return (1.0 / (s * np.sqrt(2.0 * np.pi))) * np.exp(-0.5 * ((xv - m) / s) ** 2)

    # Exact Shumailov et al. expected variance scaling: sigma_g = ((M-1)/M)^(g/2)
    sd0 = 1.0
    sd4 = ((M - 1.0) / M) ** (4.0 / 2.0)    # ~ 0.88
    sd15 = ((M - 1.0) / M) ** (15.0 / 2.0)  # ~ 0.62 -> use g=25 for dramatic late collapse (~0.45)
    sd_late = 0.44

    y0 = gauss(x, 0.0, sd0)
    y_early = gauss(x, 0.18, 0.78)
    y_late = gauss(x, 0.42, sd_late)

    ax1.plot(x, y0, color=NAVY, ls="-", lw=2.4, label="Gen 0 (Human corpus)", zorder=4)
    ax1.plot(x, y_early, color=AMBER, ls="--", lw=2.1, label="Early collapse (tails thin)", zorder=4)
    ax1.plot(x, y_late, color=RUST, ls="-.", lw=2.2, label="Late collapse (narrow mode)", zorder=4)

    ax1.fill_between(x, 0, y0, where=(np.abs(x) >= 1.75), color=NAVY, alpha=0.15, zorder=2)

    ax1.annotate("Tails vanish\nfirst", xy=(-2.15, 0.045), xytext=(-2.35, 0.36),
                 arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.2),
                 fontsize=8.8, fontweight="bold", color=NAVY, ha="center")

    ax1.set_xlim(-3.4, 3.4)
    ax1.set_ylim(0, 1.02)
    ax1.set_xlabel("Data feature / concept space")
    ax1.set_ylabel("Density")
    ax1.set_title("Recursive Synthetic Training Loses the Tails")
    ax1.legend(frameon=True, facecolor=BG, edgecolor=GRID, loc="upper left", fontsize=8.2)
    style_axes(ax1)

    # ---- Right Panel: Monte Carlo Average Variance Decay ----
    gens = np.arange(0, n_gens + 1)
    mean_pure = 100.0 * np.mean(var_pure, axis=0)
    mean_mixed = 100.0 * np.mean(var_mixed, axis=0)

    ax2.plot(gens, mean_mixed, color=GREEN, lw=2.3, marker="o", markersize=3.8,
             label="25% fresh human data retained", zorder=4)
    ax2.plot(gens, mean_pure, color=RUST, lw=2.4, marker="s", markersize=3.8,
             label="100% synthetic recursion", zorder=4)
    ax2.fill_between(gens, mean_pure, mean_mixed, color=GREEN, alpha=0.09, zorder=2)

    ax2.text(11.0, 20.0, "Information commons\ndegrades toward 0",
             color=RUST, fontsize=8.8, fontweight="bold", ha="center")

    ax2.set_xlim(0, n_gens)
    ax2.set_ylim(0, 108)
    ax2.set_xticks([0, 5, 10, 15, 20])
    ax2.set_xlabel("Training generation $g$")
    ax2.set_ylabel(r"Retained variance $\mathbb{E}[\sigma_g^2 / \sigma_0^2]$ (%)")
    ax2.set_title("Commons Preservation vs. Synthetic Collapse")
    ax2.legend(frameon=True, facecolor=BG, edgecolor=GRID, loc="upper right", fontsize=8.2)
    style_axes(ax2)

    fig.savefig(os.path.join(OUT_DIR, "fig_ai_model_collapse.png"))
    plt.close(fig)


if __name__ == "__main__":
    make_fig_externality_pigou()
    make_fig_positive_externality()
    make_fig_coase_rancher_farmer()
    make_fig_coase_land_market()
    make_fig_public_good_vertical()
    make_fig_commons_n_players()
    make_fig_ai_model_collapse()
    print("Regenerated all 7 Topic 7 figures cleanly.")
