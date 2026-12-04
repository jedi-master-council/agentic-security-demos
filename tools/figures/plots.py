"""Figure 2 of every teaching demo: the worked example on the synthetic fixture.

These are teaching visualisations, not paper panels.  They use framed cards,
dotted grids, a warm paper ground and the teaching palette in ``style.py``.
Every mark carries its value; a failure is also named in text, so colour is
never the only carrier of meaning.
"""
import textwrap

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

import style as S

KIND = {
    "good": S.PALETTE["defender"], "bad": S.PALETTE["adversary"],
    "env": S.PALETTE["env"], "agent": S.PALETTE["agent"],
    "neutral": S.PALETTE["infra"],
}


def _frame(ax, grid_axis="y"):
    ax.set_facecolor(S.PANEL_BG)
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_color(S.RULE)
        spine.set_linewidth(0.7)
    ax.tick_params(length=2.4, width=0.6, colors=S.INK, pad=2)
    ax.grid(axis=grid_axis, color=S.GRID, linestyle=(0, (1, 2)), linewidth=0.5, zorder=0)
    ax.set_axisbelow(True)


def panels(n=1, height=2.4, widths=None, titles=None):
    S.apply()
    fig, axes = plt.subplots(1, n, figsize=(S.WIDTH_IN, height),
                             gridspec_kw={"width_ratios": widths} if widths else None)
    axes = [axes] if n == 1 else list(axes)
    for i, ax in enumerate(axes):
        _frame(ax)
        if titles:
            title = f"({chr(97 + i)}) {titles[i]}" if n > 1 else titles[i]
            title = textwrap.fill(title, 76 if n == 1 else 52)
            ax.set_title(title, loc="left", fontsize=S.FS_PANEL - 0.2, color=S.INK, pad=10,
                         fontfamily=S.SERIF, fontweight="bold")
    fig.subplots_adjust(wspace=0.42, top=0.70, bottom=0.17)
    if S.CURRENT_DEMO:
        S.cover_tag(fig, S.CURRENT_DEMO)
    return fig, axes


def _style_bar(b, kind):
    face, edge = KIND.get(kind or "good", KIND["good"])
    b.set_facecolor(face)
    b.set_edgecolor(edge)
    b.set_linewidth(0.8)
    b.set_zorder(3)


def _value_box(ax, x, y, text, va="bottom", color=S.INK):
    ax.text(x, y, text, ha="center", va=va, fontsize=S.FS_NOTE - 0.4,
            color=color, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.12", fc=S.PANEL_BG, ec="none", alpha=0.88),
            zorder=5)


def threshold(ax, y, label, horizontal=True):
    edge = S.WARN
    if horizontal:
        ax.axhline(y, color=edge, lw=0.8, ls=(0, (1, 2)), zorder=2)
        x1 = ax.get_xlim()[1]
        ax.text(x1, y, " " + label, color=edge, fontsize=S.FS_NOTE - 0.3,
                va="center", ha="left", clip_on=False,
                bbox=dict(boxstyle="round,pad=0.15", fc=S.PANEL_BG, ec=S.RULE, lw=0.4))
    else:
        ax.axvline(y, color=edge, lw=0.8, ls=(0, (1, 2)), zorder=2)
        y1 = ax.get_ylim()[1]
        ax.text(y, y1, label, color=edge, fontsize=S.FS_NOTE - 0.3,
                va="bottom", ha="center", clip_on=False,
                bbox=dict(boxstyle="round,pad=0.15", fc=S.PANEL_BG, ec=S.RULE, lw=0.4))


def bars(ax, labels, values, kinds=None, fmt="{:g}", ylabel="", ylim=None, thr=None,
         thr_label=None, notes=None, rotate=0):
    kinds = kinds or ["good"] * len(values)
    bs = ax.bar(range(len(values)), values, width=0.60, zorder=3)
    for b, k in zip(bs, kinds):
        _style_bar(b, k)
    top = max([v for v in values] + [thr or 0] + [1e-9])
    ax.set_ylim(*(ylim or (0, top * 1.22)))
    span = ax.get_ylim()[1] - ax.get_ylim()[0]
    for i, v in enumerate(values):
        txt = fmt.format(v) + (("\n" + notes[i]) if notes and notes[i] else "")
        if v < 0:
            _value_box(ax, i, v - span * 0.02, txt, va="top", color=S.WARN)
        else:
            _value_box(ax, i, v + span * 0.02, txt)
    ax.set_xticks(range(len(values)))
    ax.set_xticklabels(labels, rotation=rotate, ha="right" if rotate else "center")
    ax.set_ylabel(ylabel)
    ax.set_xlim(-0.6, len(values) - 0.4)
    _frame(ax)
    if thr is not None:
        threshold(ax, thr, thr_label or "")
    return ax


def hbars(ax, labels, values, kinds=None, fmt="{:g}", xlabel="", xlim=None, thr=None,
          thr_label=None):
    kinds = kinds or ["good"] * len(values)
    ys = list(range(len(values)))[::-1]
    bs = ax.barh(ys, values, height=0.58, zorder=3)
    for b, k in zip(bs, kinds):
        _style_bar(b, k)
    top = max(list(values) + [thr or 0] + [1e-9])
    ax.set_xlim(*(xlim or (0, top * 1.25)))
    for y, v in zip(ys, values):
        ax.text(v + ax.get_xlim()[1] * 0.015, y, fmt.format(v), va="center",
                fontsize=S.FS_NOTE - 0.3, color=S.INK, fontweight="bold", zorder=5)
    ax.set_yticks(ys)
    ax.set_yticklabels(labels)
    ax.set_xlabel(xlabel)
    _frame(ax, grid_axis="x")
    if thr is not None:
        threshold(ax, thr, thr_label or "", horizontal=False)
    return ax


def grouped(ax, cats, series, fmt="{:g}", ylabel="", ylim=None, thr=None, thr_label=None,
            legend=True, rotate=0):
    """series: list of (name, values, kind)."""
    n = len(series)
    w = 0.78 / n
    top = 0
    for j, (name, vals, kind) in enumerate(series):
        xs = [i - 0.39 + w * (j + 0.5) for i in range(len(cats))]
        bs = ax.bar(xs, vals, width=w * 0.90, label=name, zorder=3)
        for b in bs:
            _style_bar(b, kind)
        top = max([top] + list(vals))
        for x, v in zip(xs, vals):
            ax.text(x, v, fmt.format(v), ha="center", va="bottom",
                    fontsize=S.FS_NOTE - 0.9, color=S.INK, zorder=5)
    lo, hi = ylim or (0, max(top, thr or 0) * 1.25 + 1e-9)
    ax.set_ylim(lo, hi + (hi - lo) * (0.20 if legend else 0))
    ax.set_xticks(range(len(cats)))
    ax.set_xticklabels(cats, rotation=rotate, ha="right" if rotate else "center")
    ax.set_ylabel(ylabel)
    _frame(ax)
    if thr is not None:
        threshold(ax, thr, thr_label or "")
    if legend:
        leg = ax.legend(loc="upper left", ncol=n, frameon=True, fancybox=True,
                        framealpha=1.0, edgecolor=S.RULE, facecolor=S.PANEL_BG,
                        handlelength=1.1, borderaxespad=0.2, columnspacing=0.8,
                        fontsize=S.FS_TICK - 0.3)
        leg.get_frame().set_linewidth(0.5)
    return ax


def strip(ax, cols, rows, col_title=None):
    """A case-outcome grid. rows: list of (row_label, [(text, kind), ...])."""
    nr, nc = len(rows), len(cols)
    for r, (label, cells) in enumerate(rows):
        y = nr - 1 - r
        ax.text(-0.15, y + 0.5, label, ha="right", va="center", fontsize=S.FS_TICK,
                color=S.INK)
        for c, (text, kind) in enumerate(cells):
            face, edge = KIND.get(kind, KIND["neutral"])
            ax.add_patch(FancyBboxPatch((c + 0.08, y + 0.10), 0.84, 0.80,
                                        boxstyle="round,pad=0,rounding_size=0.06",
                                        fc=face, ec=edge, lw=0.7, zorder=2))
            ax.text(c + 0.5, y + 0.5, text, ha="center", va="center",
                    fontsize=S.FS_NOTE - 0.2, color=edge,
                    fontweight="bold" if kind == "bad" else "normal", zorder=3)
    rotated = any(len(str(n).split("\n")[0]) > 6 for n in cols) and nc > 4
    for c, name in enumerate(cols):
        ax.text(c + 0.5, nr + 0.12, name, ha="center", va="bottom", fontsize=S.FS_TICK - 0.2,
                color=S.MUTED, rotation=30 if rotated else 0)
    if rotated:
        ax.title.set_y(1.32)
    ax.set_xlim(-0.05, nc + 0.05)
    ax.set_ylim(-0.05, nr + 0.7)
    ax.axis("off")
    if col_title:
        ax.text(nc / 2, nr + 0.62, col_title, ha="center", va="bottom",
                fontsize=S.FS_TICK - 0.2, color=S.MUTED)
    return ax


def note(ax, x, y, text, xy=None, color=None):
    """Annotation in white space with a thin leader."""
    color = color or S.MUTED
    if xy is None:
        ax.text(x, y, text, fontsize=S.FS_NOTE, color=color, style="italic")
    else:
        ax.annotate(text, xy=xy, xytext=(x, y), fontsize=S.FS_NOTE, color=color,
                    style="italic", arrowprops=dict(arrowstyle="-", lw=0.6, color=color))
