import csv
from pathlib import Path
import textwrap

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np


ROOT = Path(
    "/Users/aaron/Library/Mobile Documents/com~apple~CloudDocs/aDropbox/HKUST/Paper Draft/Agent系統評級/chi-paper"
)
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)


BLUE_DARK = "#1E5A8A"
BLUE = "#3A7EAE"
BLUE_LIGHT = "#EAF2F8"
BLUE_MID = "#D7E5F1"
GREEN_DARK = "#1F7A58"
GREEN = "#2F8C67"
GREEN_LIGHT = "#EAF5F0"
GREEN_MID = "#D8ECE1"
INK = "#17324D"
INK_SOFT = "#4F6478"
GRID = "#D7E0E8"
PAPER = "#F7F9FB"
ACCENT = "#C75B12"


plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 14,
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
    }
)


def save(fig: plt.Figure, stem: str) -> None:
    fig.savefig(FIG_DIR / f"{stem}.pdf", bbox_inches="tight", pad_inches=0.04)
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=240, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)


def card(ax, x, y, w, h, title, body, facecolor, title_color="white", body_color=INK):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.008,rounding_size=0.015",
            linewidth=1,
            edgecolor="white",
            facecolor=facecolor,
        )
    )
    ax.text(x + 0.04 * w, y + h - 0.14 * h, title, ha="left", va="top", fontsize=12, fontweight="bold", color=title_color)
    ax.text(
        x + 0.04 * w,
        y + h - 0.30 * h,
        "\n".join(textwrap.wrap(body, width=34)),
        ha="left",
        va="top",
        fontsize=10,
        color=body_color,
        linespacing=1.25,
    )


def build_ladder():
    levels = [
        ("L0", "Information\nCopilot", BLUE_DARK, BLUE_LIGHT, BLUE_MID),
        ("L1", "Fixed-Route\nAutomation", "#2C6F9F", "#EDF4FA", "#DDEAF5"),
        ("L2", "Goal-Directed\nExecution", BLUE, "#F0F6FB", "#E4EEF7"),
        ("L3", "Approval-Gated\nProduction Agent", GREEN_DARK, GREEN_LIGHT, GREEN_MID),
        ("L4", "Unattended\nBusiness System", "#2A8A63", "#EEF7F2", "#DCEFE3"),
        ("L5", "Autonomous Intelligent\nOrganization", GREEN, "#F2F9F5", "#E2F1E8"),
    ]
    row_labels = [
        "What must the human do?",
        "What can the system do?",
        "Illustrative reading",
    ]
    rows = [
        [
            "Drive, decide, and review every output.",
            "Set the route, watch exceptions, and step in when the script breaks.",
            "Watch continuously and redirect when judgment drifts.",
            "Approve critical moments and take over on request.",
            "Set policy and handle exceptions or boundary violations.",
            "Design institutions, allocate accountability, and govern the regime.",
        ],
        [
            "No autonomous external state change.",
            "Preset-route actions on scripted paths.",
            "Goal-directed, bounded multi-step execution.",
            "Carries a full task instance in production.",
            "Runs end to end inside an explicit operating envelope.",
            "Carries cross-domain work under institution-level governance.",
        ],
        [
            "Answers, drafts, and suggests, but does not touch the business.",
            "Automates routine flows, but stops on edge cases.",
            "Finds tools and steps, but still needs live watch.",
            "Usually runs itself, but people still sign off.",
            "Usually unattended inside clear operating boundaries.",
            "Theoretical full-automation endpoint, not an observed product class.",
        ],
    ]

    fig = plt.figure(figsize=(15.6, 5.2))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    left, right, bottom, top = 0.03, 0.985, 0.06, 0.96
    label_col_w = 0.135
    grid_left = left + label_col_w
    grid_w = right - grid_left
    col_w = grid_w / 6.0
    header_top, header_h = 0.92, 0.12
    group_h, row_gap, row_h = 0.05, 0.014, 0.18
    ax.add_patch(Rectangle((left - 0.012, bottom - 0.02), right - left + 0.02, top - bottom + 0.01, fill=False, linewidth=1.2, edgecolor="#B9C8D6"))

    for i, (lvl, name, dark, light, band) in enumerate(levels):
        x = grid_left + i * col_w
        ax.add_patch(Rectangle((x, header_top - header_h), col_w - 0.004, header_h, facecolor=dark, edgecolor="white", linewidth=1.2))
        ax.text(x + (col_w - 0.004) / 2, header_top - header_h / 2 + 0.016, lvl, ha="center", va="center", fontsize=19.5, fontweight="bold", color="white")
        ax.text(x + (col_w - 0.004) / 2, header_top - header_h / 2 - 0.024, name, ha="center", va="center", fontsize=10.8, color="white", linespacing=1.04)

    group_y = header_top - header_h - 0.015 - group_h
    ax.add_patch(Rectangle((grid_left, group_y), 3 * col_w - 0.004, group_h, facecolor="#BFD4E6", edgecolor="white", linewidth=1.0))
    ax.add_patch(Rectangle((grid_left + 3 * col_w, group_y), 3 * col_w - 0.004, group_h, facecolor="#C7E2D1", edgecolor="white", linewidth=1.0))
    ax.text(grid_left + (3 * col_w - 0.004) / 2, group_y + group_h / 2, "Human-led regimes", ha="center", va="center", fontsize=11, fontweight="bold", color="#214B6B")
    ax.text(grid_left + 3 * col_w + (3 * col_w - 0.004) / 2, group_y + group_h / 2, "System-led regimes", ha="center", va="center", fontsize=11, fontweight="bold", color="#215A45")

    row_top = group_y - 0.018
    for r, label in enumerate(row_labels):
        y1 = row_top - r * (row_h + row_gap)
        y0 = y1 - row_h
        ax.add_patch(Rectangle((left, y0), label_col_w - 0.012, row_h, facecolor=PAPER, edgecolor=GRID, linewidth=1.0))
        ax.text(left + (label_col_w - 0.012) / 2, y0 + row_h / 2, "\n".join(textwrap.wrap(label, width=18)), ha="center", va="center", fontsize=11.7, fontweight="bold", color="#24425C")

        for i, (_, _, _, light, band) in enumerate(levels):
            x = grid_left + i * col_w
            fill = band if r == 0 else light
            ax.add_patch(Rectangle((x, y0), col_w - 0.004, row_h, facecolor=fill, edgecolor="white", linewidth=1.0))
            width = 24
            if i == 5:
                width = 22
            ax.text(
                x + (col_w - 0.004) / 2,
                y0 + row_h / 2,
                "\n".join(textwrap.wrap(rows[r][i], width=width)),
                ha="center",
                va="center",
                fontsize=10.6,
                color=INK,
                linespacing=1.15,
            )

    save(fig, "agent-autonomy-ladder")


def build_compass():
    facets = [
        ("Capability", "How much planning and execution competence the system shows.", "Runtime traces, orchestration code, product behavior docs.", "High capability without control surfaces amplifies downstream mismatch risk."),
        ("Authority", "How much external power the system holds over tools, data, and state.", "IAM mappings, action specs, tool permissions, allowlists.", "Authority determines whether mistakes stay local or become real-world side effects."),
        ("Watch", "How much supervisory watch is built into operation.", "Approval steps, interrupt logic, rollback paths, escalation hooks.", "Watch separates bounded assistance from production autonomy."),
        ("Trace", "How visible and reconstructable actions remain after execution.", "Audit logs, request IDs, provenance links, retention controls.", "Trace turns failures into accountable, reviewable events."),
        ("Spillover", "How large the likely external consequences are when things go wrong.", "Threat models, benchmark results, exposure analysis, misuse scenarios.", "Spillover is the practical reason stronger autonomy demands stronger safeguards."),
        ("Governance", "How deeply the system is embedded in accountable organizational practice.", "Ownership records, incident response plans, review cycles, management controls.", "Governance determines whether autonomy is durable, reviewable, and institutionally bounded."),
    ]

    fig = plt.figure(figsize=(14.6, 6.4))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    coords = [
        (0.04, 0.53), (0.355, 0.53), (0.67, 0.53),
        (0.04, 0.11), (0.355, 0.11), (0.67, 0.11),
    ]
    colors_row = [BLUE_LIGHT, BLUE_LIGHT, BLUE_LIGHT, GREEN_LIGHT, GREEN_LIGHT, GREEN_LIGHT]
    title_colors = [BLUE_DARK, BLUE_DARK, BLUE_DARK, GREEN_DARK, GREEN_DARK, GREEN_DARK]
    for (title, measure, evidence, why), (x, y), fc, tc in zip(facets, coords, colors_row, title_colors):
        ax.add_patch(
            FancyBboxPatch((x, y), 0.275, 0.31, boxstyle="round,pad=0.012,rounding_size=0.02", linewidth=1.2, edgecolor=GRID, facecolor=fc)
        )
        ax.text(x + 0.018, y + 0.275, title, ha="left", va="top", fontsize=14.5, fontweight="bold", color=tc)
        ax.text(x + 0.018, y + 0.228, "\n".join(textwrap.wrap("Measures: " + measure, width=39)), ha="left", va="top", fontsize=10.2, color=INK, linespacing=1.18)
        ax.text(x + 0.018, y + 0.13, "\n".join(textwrap.wrap("Evidence: " + evidence, width=39)), ha="left", va="top", fontsize=9.8, color=INK_SOFT, linespacing=1.18)
        ax.text(x + 0.018, y + 0.06, "\n".join(textwrap.wrap("Why it matters: " + why, width=39)), ha="left", va="top", fontsize=9.6, color=ACCENT, linespacing=1.18)
    save(fig, "autonomy-compass")


def build_corpus_dashboard():
    oss_path = ROOT.parent / "agent-oss-projects-rated.csv"
    closed_path = ROOT.parent / "closed-model-products-rated.csv"
    with oss_path.open() as f:
        oss_rows = list(csv.DictReader(f))
    with closed_path.open() as f:
        closed_rows = list(csv.DictReader(f))

    oss_total = len(oss_rows)
    closed_total = len(closed_rows)
    provider_total = len({r["company_name"] for r in closed_rows})
    app_count = sum(r["project_kind"] == "application" for r in oss_rows)
    framework_count = sum(r["project_kind"] == "framework" for r in oss_rows)

    nl_count = framework_count
    app_level_counts = {"L0": 0, "L1": 0, "L2": 0, "L3-L5": 0}
    for row in oss_rows:
        if row["project_kind"] == "framework":
            continue
        lvl = row["l_level"]
        if lvl in {"L0", "L1", "L2"}:
            app_level_counts[lvl] += 1
        else:
            app_level_counts["L3-L5"] += 1
    overall_levelability = (
        f"NL {nl_count / oss_total * 100:.1f}%  |  "
        f"L0 {app_level_counts['L0'] / oss_total * 100:.1f}%  |  "
        f"L1 {app_level_counts['L1'] / oss_total * 100:.1f}%  |  "
        f"L2 {app_level_counts['L2'] / oss_total * 100:.1f}%  |  "
        f"L3+ {app_level_counts['L3-L5'] / oss_total * 100:.1f}%"
    )
    app_level_summary = (
        f"Within applications: L0 {app_level_counts['L0'] / app_count * 100:.1f}%  |  "
        f"L1 {app_level_counts['L1'] / app_count * 100:.1f}%  |  "
        f"L2 {app_level_counts['L2'] / app_count * 100:.1f}%"
    )

    oss_labels = ["Applications", "Frameworks"]
    oss_vals = [
        round(app_count / oss_total * 100, 1),
        round(framework_count / oss_total * 100, 1),
    ]

    subtype_order = [
        ("chat", "S0 Chat / info"),
        ("search", "S1 Search"),
        ("coding", "S2 Coding"),
        ("model_api", "S3 Model / API"),
        ("workflow_automation", "S4 Workflow"),
        ("agent_builder", "S5 Agent builder"),
        ("enterprise_platform", "S6 Enterprise platform"),
        ("autonomous_system", "S7 Boundary probe"),
    ]
    subtype_counts = {code: 0 for code, _ in subtype_order}
    for row in closed_rows:
        subtype_counts[row["product_type"]] += 1
    closed_labels = [label for _, label in subtype_order]
    closed_vals = [round(subtype_counts[code] / closed_total * 100, 1) for code, _ in subtype_order]

    fig = plt.figure(figsize=(14.8, 7.0))
    gs = fig.add_gridspec(
        2,
        3,
        height_ratios=[1.0, 0.22],
        width_ratios=[1.05, 1.2, 1.2],
        hspace=0.15,
        wspace=0.28,
        left=0.06,
        right=0.98,
        top=0.95,
        bottom=0.08,
    )

    ax0 = fig.add_subplot(gs[0, 0])
    ax1 = fig.add_subplot(gs[0, 1])
    ax2 = fig.add_subplot(gs[0, 2])
    ax3 = fig.add_subplot(gs[1, :])

    for ax in [ax0, ax1, ax2, ax3]:
        ax.set_facecolor("white")

    ax0.axis("off")
    for i, (title, value, note, color1, color2) in enumerate([
        ("Open-source corpus", f"{oss_total:,}", "GitHub projects with stars ≥ 500", BLUE_DARK, BLUE_LIGHT),
        ("Closed-source corpus", f"{closed_total:,}", f"Named products from {provider_total} providers", GREEN_DARK, GREEN_LIGHT),
    ]):
        y = 0.54 - i * 0.40
        ax0.add_patch(FancyBboxPatch((0.02, y), 0.92, 0.30, boxstyle="round,pad=0.015,rounding_size=0.02", facecolor=color2, edgecolor=GRID, linewidth=1.2))
        ax0.text(0.08, y + 0.23, title, ha="left", va="center", fontsize=13, fontweight="bold", color=color1)
        ax0.text(0.08, y + 0.12, value, ha="left", va="center", fontsize=30, fontweight="bold", color=color1)
        ax0.text(0.08, y + 0.04, note, ha="left", va="center", fontsize=10.2, color=INK_SOFT)
    ax0.text(
        0.02,
        0.02,
        "\n".join(
            textwrap.wrap(
                "Released files serialize stable top-level object tags and public surface subtypes; frameworks are held in a coarse NL bucket for nominal ladder purposes.",
                width=46,
            )
        ),
        ha="left",
        va="bottom",
        fontsize=9.6,
        color=INK_SOFT,
    )

    oss_colors = [BLUE_LIGHT, BLUE]
    ax1.bar(oss_labels, oss_vals, color=oss_colors, edgecolor="white")
    ax1.set_title("Released OSS object tags", loc="left", fontsize=13, color=INK, fontweight="bold")
    ax1.set_ylim(0, 75)
    ax1.set_ylabel("Share of OSS corpus (%)")
    ax1.grid(axis="y", color="#E7EEF4")
    ax1.spines[["top", "right"]].set_visible(False)
    for x, v in enumerate(oss_vals):
        ax1.text(x, v + 1.3, f"{v:.1f}%", ha="center", va="bottom", fontsize=9.5, color=INK)

    ypos = np.arange(len(closed_labels))
    ax2.barh(
        ypos,
        closed_vals,
        color=[GREEN_DARK, "#2F8C67", "#54A07B", "#6CB08D", "#84BFA0", "#9CCEB2", "#B3DCC3", "#CAE8D5"],
    )
    ax2.set_yticks(ypos, closed_labels)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 30)
    ax2.set_title("Closed-source public surface subtypes", loc="left", fontsize=13, color=INK, fontweight="bold")
    ax2.set_xlabel("Share of closed corpus (%)")
    ax2.grid(axis="x", color="#E8F0EB")
    ax2.spines[["top", "right"]].set_visible(False)
    for y, v in zip(ypos, closed_vals):
        ax2.text(v + 0.6, y, f"{v:.1f}%", va="center", fontsize=9.5, color=INK)

    ax3.axis("off")
    ax3.add_patch(FancyBboxPatch((0.01, 0.18), 0.47, 0.64, boxstyle="round,pad=0.015,rounding_size=0.02", facecolor=PAPER, edgecolor=GRID))
    ax3.add_patch(FancyBboxPatch((0.52, 0.18), 0.47, 0.64, boxstyle="round,pad=0.015,rounding_size=0.02", facecolor=PAPER, edgecolor=GRID))
    ax3.text(0.03, 0.60, "Coarse levelability proxy", ha="left", va="center", fontsize=11.5, fontweight="bold", color=INK)
    ax3.text(
        0.03,
        0.40,
        "In the full schema, only D2/D3 items with E2/E3 public evidence are levelable. In the frozen release, frameworks are held in NL while applications remain provisionally levelable.",
        ha="left",
        va="center",
        fontsize=10.6,
        color=INK_SOFT,
        wrap=True,
    )
    ax3.text(0.54, 0.60, "Open-source outcome", ha="left", va="center", fontsize=11.5, fontweight="bold", color=INK)
    ax3.text(
        0.54,
        0.40,
        overall_levelability + "\n" + app_level_summary + "\nNo public-evidence L3+ cases in the frozen OSS corpus.",
        ha="left",
        va="center",
        fontsize=10.6,
        color=INK_SOFT,
    )

    save(fig, "corpus-overview-dashboard")


def build_authority_governance_density():
    matrix = np.zeros((6, 6), dtype=int)
    csv_path = ROOT.parent / "agent-oss-projects-rated.csv"
    with csv_path.open() as f:
        for row in csv.DictReader(f):
            authority = int(row["a"])
            governance = int(row["g"])
            matrix[governance, authority] += 1

    display = matrix[::-1, :]
    fig = plt.figure(figsize=(6.9, 5.8))
    ax = fig.add_axes([0.12, 0.12, 0.74, 0.78])
    cmap = colors.LinearSegmentedColormap.from_list(
        "govgap", ["#F7F9FB", "#D7E5F1", "#8EB8D7", BLUE_DARK, GREEN_DARK]
    )
    im = ax.imshow(display, cmap=cmap, aspect="auto")
    ax.set_xticks(np.arange(6), [str(i) for i in range(6)])
    ax.set_yticks(np.arange(6), [str(i) for i in range(5, -1, -1)])
    ax.set_xlabel("Authority score")
    ax.set_ylabel("Governance score")
    ax.set_title("Open-source authority vs. governance density", loc="left", fontsize=12.5, color=INK, fontweight="bold")
    for y in range(display.shape[0]):
        for x in range(display.shape[1]):
            val = int(display[y, x])
            ax.text(
                x,
                y,
                str(val),
                ha="center",
                va="center",
                fontsize=8.8,
                color="white" if val >= 80 else INK,
            )
    ax.set_xticks(np.arange(-0.5, 6, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, 6, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.5)
    ax.tick_params(which="minor", bottom=False, left=False)
    for spine in ax.spines.values():
        spine.set_visible(False)

    cax = fig.add_axes([0.88, 0.18, 0.03, 0.64])
    cbar = fig.colorbar(im, cax=cax)
    cbar.set_label("Project count")

    ax.text(
        0.01,
        -0.18,
        "Dark concentration at low governance and low authority indicates a public-evidence and readiness gap.",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=9.4,
        color=INK_SOFT,
    )

    save(fig, "authority-governance-density")


def build_oss_profiles():
    data = np.array(
        [
            [2.25, 0.68, 0.28, 1.10, 0.88, 0.32],
            [2.27, 2.47, 0.35, 1.04, 2.80, 0.35],
            [3.95, 2.35, 0.58, 2.17, 2.95, 0.85],
            [3.64, 4.59, 0.78, 1.96, 4.85, 0.69],
            [4.57, 4.58, 2.05, 3.71, 4.88, 3.04],
        ]
    )
    shares = np.array([23.2, 20.9, 20.1, 25.1, 10.7])
    profiles = ["P0", "P1", "P2", "P3", "P4"]
    facets = ["Capability", "Authority", "Watch", "Trace", "Spillover", "Governance"]
    fig = plt.figure(figsize=(14.8, 6.1))
    gs = fig.add_gridspec(1, 2, width_ratios=[4.8, 1.45], wspace=0.18, left=0.055, right=0.98, top=0.95, bottom=0.15)
    ax = fig.add_subplot(gs[0, 0])
    ax_bar = fig.add_subplot(gs[0, 1])

    cmap = colors.LinearSegmentedColormap.from_list("agentheat", ["#F3F7FB", "#9AC2DE", BLUE_DARK, GREEN_DARK])
    im = ax.imshow(data, aspect="auto", cmap=cmap, vmin=0, vmax=5)
    ax.set_xticks(np.arange(len(facets)), facets)
    ax.set_yticks(np.arange(len(profiles)), profiles)
    ax.set_title("Mean six-facet profile", loc="left", fontsize=12.5, fontweight="bold", color=INK)
    ax.tick_params(axis="x", rotation=18)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            ax.text(j, i, f"{data[i, j]:.2f}", ha="center", va="center", fontsize=9, color="white" if data[i, j] > 2.8 else INK)
    for spine in ax.spines.values():
        spine.set_visible(False)
    cbar = fig.colorbar(im, ax=ax, fraction=0.028, pad=0.02)
    cbar.set_label("Mean facet score")

    y = np.arange(len(profiles))
    colors_bar = [BLUE_LIGHT, "#BFD7EA", "#92B9D8", "#4F8EB8", GREEN_DARK]
    ax_bar.barh(y, shares, color=colors_bar)
    ax_bar.set_yticks(y, profiles)
    ax_bar.invert_yaxis()
    ax_bar.set_xlim(0, 30)
    ax_bar.set_xlabel("Share (%)")
    ax_bar.set_title("Profile share", loc="left", fontsize=13, fontweight="bold", color=INK)
    ax_bar.grid(axis="x", color="#E6EDF3")
    ax_bar.spines[["top", "right"]].set_visible(False)
    for yi, val in zip(y, shares):
        ax_bar.text(val + 0.6, yi, f"{val:.1f}%", va="center", fontsize=9.5, color=INK)

    save(fig, "oss-empirical-profiles")


def build_commercial_archetypes():
    archetypes = [
        ("Information copilots", 16, "ChatGPT, Claude, Gemini, Kimi", "Smart assistants that answer, search, summarize, and draft."),
        ("Execution surfaces", 16, "OpenAI API, Anthropic API, Gemini API, Codex", "Tools for steering execution, not finished autonomous systems."),
        ("Delegated workflow products", 12, "Deep Research, Amazon Q, Copilot Studio, AutoGLM", "Task-taking products with visible delegation or approval points."),
        ("Organizational platforms", 8, "Bedrock, Azure OpenAI Service, Qianfan, NVIDIA NIM", "Deployment shells with runtime, policy, and administrative layers."),
        ("Boundary probe", 1, "Operator", "Broad actuation surface without documented institution-level governance."),
    ]
    colors_cards = [BLUE_LIGHT, "#DCEAF4", "#D7EBDD", "#E7F1EC", "#F4EFE6"]
    accents = [BLUE_DARK, BLUE, GREEN_DARK, GREEN, ACCENT]

    fig = plt.figure(figsize=(14.6, 7.2))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    card_h = 0.158
    gap = 0.018
    y = 0.80
    for i, ((title, count, reps, reading), fc, ac) in enumerate(zip(archetypes, colors_cards, accents)):
        ax.add_patch(FancyBboxPatch((0.04, y), 0.92, card_h, boxstyle="round,pad=0.012,rounding_size=0.02", facecolor=fc, edgecolor=GRID, linewidth=1.1))
        ax.add_patch(FancyBboxPatch((0.055, y + 0.025), 0.12, card_h - 0.05, boxstyle="round,pad=0.012,rounding_size=0.02", facecolor=ac, edgecolor="none"))
        ax.text(0.115, y + card_h / 2 + 0.01, str(count), ha="center", va="center", fontsize=24, fontweight="bold", color="white")
        ax.text(0.115, y + card_h / 2 - 0.035, "products", ha="center", va="center", fontsize=10, color="white")
        ax.text(0.195, y + card_h - 0.028, title, ha="left", va="top", fontsize=13.5, fontweight="bold", color=ac)
        ax.text(0.195, y + card_h - 0.078, "\n".join(textwrap.wrap("Examples: " + reps, width=82)), ha="left", va="top", fontsize=10.2, color=INK, linespacing=1.18)
        ax.text(0.195, y + 0.022, "\n".join(textwrap.wrap("Reading: " + reading, width=82)), ha="left", va="bottom", fontsize=10.1, color=INK_SOFT, linespacing=1.18)
        y -= card_h + gap

    save(fig, "commercial-archetypes")


def build_workflow():
    steps = [
        ("Public evidence\ncollection", BLUE_LIGHT, BLUE_DARK),
        ("Compass\ncoding", BLUE_LIGHT, BLUE_DARK),
        ("Provisional\nL-level", "#EEF4F8", BLUE_DARK),
        ("Confidence\ntagging", "#F5F7F9", INK),
        ("Expert\nadjudication", GREEN_LIGHT, GREEN_DARK),
        ("Autonomy\nReview", GREEN_MID, GREEN_DARK),
    ]
    fig = plt.figure(figsize=(14.6, 2.45))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    left = 0.05
    gap = 0.018
    w = 0.135
    h = 0.50
    y = 0.24
    for i, (label, fc, tc) in enumerate(steps):
        x = left + i * (w + gap)
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.03", facecolor=fc, edgecolor=GRID, linewidth=1.1))
        ax.text(x + w / 2, y + h / 2 + 0.02, label, ha="center", va="center", fontsize=12, fontweight="bold", color=tc)
        if i < len(steps) - 1:
            ax.annotate("", xy=(x + w + gap * 0.72, y + h / 2), xytext=(x + w, y + h / 2), arrowprops=dict(arrowstyle="->", lw=2, color=INK_SOFT))

    ax.text(
        0.05,
        0.18,
        "Public evidence, level assignment, and governance sufficiency remain separate judgments throughout the review path.",
        ha="left",
        va="center",
        fontsize=9.5,
        color=INK_SOFT,
    )

    save(fig, "evidence-to-rating-workflow")


def build_risk_matrix():
    labels_x = ["Authority 0-1", "Authority 2-3", "Authority 4-5"]
    labels_y = ["R0-R1", "R2-R3", "R4-R5"]
    cells = [
        ["Minimal\ntrace", "Baseline trace\n+ monitoring", "Oversight gating for\nsensitive actions"],
        ["Trace ≥ 2", "Watch ≥ 2\nTrace ≥ 3", "Watch ≥ 3\nRollback\nTrace ≥ 4"],
        ["Rarely justified", "Strong watch + trace\nDedicated\ngovernance", "Certification +\ncontinuous\nmonitoring"],
    ]
    severity = np.array([[1, 2, 3], [2, 3, 4], [4, 4, 5]])
    cmap = colors.LinearSegmentedColormap.from_list("risk", ["#EEF6F1", "#CFE7D8", "#F4E2B8", "#E9B06E", "#C86432"])

    fig = plt.figure(figsize=(7.0, 5.7))
    ax = fig.add_axes([0.12, 0.09, 0.80, 0.84])
    ax.imshow(severity, cmap=cmap, vmin=1, vmax=5)
    ax.set_xticks(np.arange(3), labels_x)
    ax.set_yticks(np.arange(3), labels_y)
    ax.set_xlabel("Authority")
    ax.set_ylabel("Domain risk")
    for i in range(3):
        for j in range(3):
            ax.text(j, i, cells[i][j], ha="center", va="center", fontsize=10.0, color=INK)
    ax.set_xticks(np.arange(-0.5, 3, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, 3, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", bottom=False, left=False)
    for spine in ax.spines.values():
        spine.set_visible(False)
    save(fig, "risk-bounded-governance")


def main():
    build_ladder()
    build_compass()
    build_corpus_dashboard()
    build_authority_governance_density()
    build_oss_profiles()
    build_commercial_archetypes()
    build_workflow()
    build_risk_matrix()


if __name__ == "__main__":
    main()
