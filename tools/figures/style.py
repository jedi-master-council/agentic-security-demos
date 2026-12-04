"""Shared figure style for the teaching demos.

The teaching figures have their own visual identity, deliberately different from
the research papers: a warm paper ground, white cards, teal for the defender or
verdict, terracotta for the adversary or failure, olive for the environment,
amber for the agent and slate for infrastructure.  Papers use a cooler
indigo/crimson palette, L-shaped axes and a print-journal layout; these figures
use framed panels, dotted grids and a small "teaching demo" cover tag instead.

The tag is not decoration: it makes a teaching figure recognisable at a glance,
including when a reader has both the demo and a manuscript open.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

PALETTE = {
    "defender": ("#D8ECE8", "#216365"),
    "adversary": ("#F3DDD4", "#A64B2A"),
    "env": ("#E7EFD8", "#4F6B3A"),
    "agent": ("#F6E7C9", "#9A6B1F"),
    "infra": ("#E8EAEC", "#59636B"),
    "verdict": ("#D8ECE8", "#216365"),
}
INK = "#1E2A32"
MUTED = "#5D6A70"
GOOD = PALETTE["defender"]
BAD = PALETTE["adversary"]
NEUTRAL = PALETTE["infra"]

PAPER = "#FBF8F0"
PANEL_BG = "#FFFDF8"
GRID = "#E6DDCB"
RULE = "#D8CEBC"
ACCENT = "#216365"
WARN = "#A64B2A"

FONT = "DejaVu Sans"
SERIF = "DejaVu Serif"
MONO = "DejaVu Sans Mono"
FS_ROLE = 8.0
FS_LAW = 7.2
FS_NOTE = 6.8
FS_FLOW = 6.8
FS_AXIS = 7.4
FS_TICK = 6.8
FS_PANEL = 8.2

WIDTH_IN = 7.0  # print width: the full text width of a two-column page

# Set by tools/figures/build.py before each demo is drawn, so every figure can
# carry its own number.  None is valid when a primitive is used directly.
CURRENT_DEMO = None


def apply():
    plt.rcParams.update({
        "font.family": FONT,
        "font.size": FS_AXIS,
        "axes.titlesize": FS_PANEL,
        "axes.labelsize": FS_AXIS,
        "xtick.labelsize": FS_TICK,
        "ytick.labelsize": FS_TICK,
        "legend.fontsize": FS_TICK,
        "axes.spines.top": True,
        "axes.spines.right": True,
        "axes.linewidth": 0.7,
        "axes.edgecolor": RULE,
        "axes.facecolor": PANEL_BG,
        "axes.labelcolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "grid.color": GRID,
        "grid.linewidth": 0.5,
        "grid.linestyle": (0, (1, 2)),
        "axes.axisbelow": True,
        "figure.facecolor": PAPER,
        "savefig.facecolor": PAPER,
        "svg.fonttype": "path",
        "svg.hashsalt": "agentic-security-demos",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "figure.dpi": 100,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.05,
    })


PREVIEW_DIR = None  # set to a directory to also write PNG previews for visual checks


def cover_tag(fig, demo=None, right="synthetic fixture · descriptive only"):
    """Put the teaching provenance on the figure itself.

    Papers and teaching demos are often read side by side.  The tag makes the
    teaching object unmistakable even if a screenshot loses its filename.
    """
    left = f"TEACHING DEMO {demo}" if demo else "TEACHING DEMO"
    fig.text(0.008, 0.992, left, ha="left", va="top", fontsize=6.2,
             fontweight="bold", color=ACCENT, family=FONT)
    fig.text(0.992, 0.992, right, ha="right", va="top", fontsize=6.0,
             style="italic", color=MUTED, family=FONT)


def save(fig, path):
    """Write a deterministic SVG (no timestamp, no user or machine names)."""
    fig.savefig(path, format="svg", metadata={"Date": None, "Creator": None})
    if PREVIEW_DIR:
        import os
        name = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(path))))
        fig.savefig(os.path.join(PREVIEW_DIR, name + "_" + os.path.basename(path)[:-4] + ".png"), dpi=200)
    plt.close(fig)
