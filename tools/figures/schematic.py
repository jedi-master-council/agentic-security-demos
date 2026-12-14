"""Figure 1 of every teaching demo: the procedure as a teaching worksheet.

A spec is a dict:
  stages : list of (kind, role, law, note)   kind in defender|env|agent|infra
  flows  : list of labels for the arrows between consecutive boxes (len = boxes - 1)
  output : optional (role, law, note) drawn as the final verdict box
  scopes : optional list of (first, last, caption)   tinted trust domain/scope
  adversary : optional list of (stage_index, label)  dotted terracotta path
  demo   : optional demo number, used by the cover tag

Each step is a worksheet card: a tinted header band with a numbered disc, the
role in a serif face, the exact rule on a monospace chip, and a plain-language
note underneath.  The cards sit on a faint dot grid; scopes are solid tinted
bands with the caption in the band's top strip, not dashed paper-style panels.
"""
import textwrap

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

from style import (FONT, FS_FLOW, FS_LAW, FS_NOTE, FS_ROLE, INK, MONO,
                   MUTED, PALETTE, PAPER, PANEL_BG, RULE, SERIF, WIDTH_IN,
                   apply, cover_tag, save)

BOX_H = 1.48
GAP = 0.62
CHANNEL = 0.74
SCOPE_PAD = 0.30   # label strip above the cards of a scope band
SCOPE_LIP = 0.06   # how far the band reaches below the cards
ADV_H = 0.30
ADV_GAP = 0.26
MARGIN = 0.06
HEADER = 0.34
SHADOW = "#E9E1D3"
CHIP = "#F6F0E2"
FLOW_INK = "#46545B"
SCOPE_EDGE = "#C3B295"
SCOPE_INK = "#7A6A4F"


def _wrap(text, width_in, fs, mono=False):
    chars = max(6, int(width_in / (fs * (0.0088 if mono else 0.0078))))
    return textwrap.wrap(text, chars) if text else []


def _box(ax, x, y, w, h, kind, role, law, note, number=None):
    face, edge = PALETTE[kind]
    ax.add_patch(FancyBboxPatch((x + 0.025, y - 0.025), w, h,
                                boxstyle="round,pad=0,rounding_size=0.07",
                                fc=SHADOW, ec="none", zorder=1))
    card = FancyBboxPatch((x, y), w, h,
                          boxstyle="round,pad=0,rounding_size=0.07",
                          fc=PANEL_BG, ec=edge, lw=1.15, zorder=2)
    ax.add_patch(card)

    tx = x + (0.38 if number is not None else 0.18)
    role_lines = _wrap(role, x + w - 0.14 - tx, FS_ROLE)[:2]
    band_h = 0.13 + 0.128 * len(role_lines)
    band = Rectangle((x + 0.012, y + h - band_h), w - 0.024, band_h - 0.012,
                     fc=face, ec="none", zorder=2.1)
    ax.add_patch(band)
    band.set_clip_path(card)

    ax.add_patch(Rectangle((x + 0.05, y + 0.06), 0.065, h - 0.12,
                           fc=edge, ec="none", zorder=3))
    if number is not None:
        cy = y + h - 0.129
        ax.add_patch(Circle((x + 0.205, cy), 0.10, fc=edge, ec=PANEL_BG,
                            lw=0.9, zorder=4))
        ax.text(x + 0.205, cy, str(number), ha="center", va="center",
                fontsize=6.6, color="white", fontweight="bold", family=FONT, zorder=5)

    for j, ln in enumerate(role_lines):
        ax.text(tx, y + h - 0.129 - j * 0.128, ln, ha="left", va="center",
                fontsize=FS_ROLE, fontweight="bold", color=edge,
                family=SERIF, zorder=5)

    law_lines = _wrap(law, w - 0.40, FS_LAW, mono=True)[:3]
    chip_h = 0.15 + 0.105 * len(law_lines)
    note_lines = _wrap(note, w - 0.24, FS_NOTE)[:3]
    block = chip_h + 0.05 + 0.098 * len(note_lines)
    avail = h - band_h - 0.10
    content_top = y + h - band_h - max(0.03, (avail - block) / 2)
    chip_y = content_top - chip_h

    ax.add_patch(FancyBboxPatch((x + 0.16, chip_y), w - 0.32, chip_h,
                                boxstyle="round,pad=0,rounding_size=0.04",
                                fc=CHIP, ec=RULE, lw=0.4, zorder=3))
    for j, ln in enumerate(law_lines):
        ax.text(x + w / 2, chip_y + chip_h - 0.075 - j * 0.105, ln,
                ha="center", va="center", fontsize=FS_LAW, family=[MONO, FONT],
                color=INK, zorder=4)

    ty = chip_y - 0.05 - 0.049
    for ln in note_lines:
        ax.text(x + w / 2, ty, ln, ha="center", va="center", fontsize=FS_NOTE,
                color=MUTED, family=FONT, zorder=4)
        ty -= 0.098


def _arrow(ax, pts, color=FLOW_INK, dashed=False, lw=1.0):
    for (x0, y0), (x1, y1) in zip(pts[:-2], pts[1:-1]):
        ax.plot([x0, x1], [y0, y1], color=color, lw=lw,
                ls=(0, (1, 2)) if dashed else "-", solid_capstyle="round", zorder=4)
    ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>", mutation_scale=9,
                                 color=color, lw=lw, ls=(0, (1, 2)) if dashed else "-",
                                 shrinkA=0, shrinkB=0, zorder=4))


def _flow_label(ax, x, y, text, max_w=None):
    if not text:
        return
    lines = _wrap(text, max_w, FS_FLOW) if max_w else [text]
    ax.text(x, y, "\n".join(lines), ha="center", va="center", fontsize=FS_FLOW,
            color=INK, linespacing=1.05,
            bbox=dict(boxstyle="round,pad=0.15", fc=PAPER, ec=RULE, lw=0.4),
            zorder=6)


def render(spec, path):
    apply()
    boxes = [tuple(s)[:4] for s in spec["stages"]]
    if spec.get("output"):
        r, l, n = spec["output"]
        boxes.append(("verdict", r, l, n))
    k = len(boxes)
    rows = 2 if k >= 5 else 1
    per_row = (k + 1) // 2 if rows == 2 else k
    usable = WIDTH_IN - 2 * MARGIN
    w = (usable - (per_row - 1) * GAP) / per_row

    adv = spec.get("adversary") or []
    scoped = bool(spec.get("scopes"))
    scope_pad = SCOPE_PAD if scoped else 0.0
    adv_rows = {i // per_row for i, _ in adv}
    top_pad = (scope_pad + ADV_GAP + ADV_H) if 0 in adv_rows else 0.0
    bot_pad = (ADV_GAP + ADV_H) if (1 in adv_rows and rows == 2) else 0.0
    gap_rows = CHANNEL + SCOPE_LIP + scope_pad

    height = (HEADER + top_pad + scope_pad + rows * BOX_H
              + (rows - 1) * gap_rows + bot_pad + 0.10)
    fig = plt.figure(figsize=(WIDTH_IN, height), facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, WIDTH_IN)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_facecolor(PAPER)

    # faint dot grid: the worksheet ground
    xs, ys = [], []
    yy = 0.15
    while yy < height - 0.10:
        xx = 0.15
        while xx < WIDTH_IN - 0.10:
            xs.append(xx)
            ys.append(yy)
            xx += 0.25
        yy += 0.25
    ax.plot(xs, ys, ls="none", marker=".", ms=0.7, color="#E4DBCA", zorder=0)

    content_top = height - HEADER
    row_top = []
    top = content_top - top_pad - scope_pad
    for _ in range(rows):
        row_top.append(top)
        top = top - BOX_H - gap_rows

    pos = []
    for i in range(k):
        r, c = divmod(i, per_row)
        n_in_row = min(per_row, k - r * per_row)
        offset = (per_row - n_in_row) * (w + GAP) / 2
        x = MARGIN + offset + c * (w + GAP)
        pos.append((x, row_top[r] - BOX_H))

    # scope bands: a solid tint with the caption in the strip above the cards
    labelled = set()
    for first, last, caption in spec.get("scopes") or []:
        last = min(last, k - 1)
        runs = []
        run = [first]
        for i in range(first + 1, last + 1):
            if i // per_row != run[-1] // per_row:
                runs.append(run)
                run = [i]
            else:
                run.append(i)
        runs.append(run)
        for run in runs:
            r = run[0] // per_row
            xs_ = [pos[i][0] for i in run]
            x0, x1 = min(xs_) - 0.05, max(xs_) + w + 0.05
            first_run = caption not in labelled
            head = scope_pad if first_run else 0.08
            y0 = row_top[r] - BOX_H - SCOPE_LIP
            y1 = row_top[r] + head - 0.03
            ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0,
                                        boxstyle="round,pad=0,rounding_size=0.08",
                                        fc="#F1EADA", ec=SCOPE_EDGE, lw=0.7, zorder=0.6))
            if not first_run:
                continue
            labelled.add(caption)
            cap_lines = _wrap(caption.upper(), x1 - x0 - 0.20, FS_NOTE - 0.8)[:2]
            for j, ln in enumerate(cap_lines):
                ax.text(x0 + 0.10, y1 - 0.095 - j * 0.100, ln, ha="left", va="center",
                        fontsize=FS_NOTE - 0.8, color=SCOPE_INK, fontweight="bold",
                        family=FONT, zorder=3)

    for i, (kind, role, law, note) in enumerate(boxes):
        x, y = pos[i]
        num = i + 1 if kind != "verdict" else None
        _box(ax, x, y, w, BOX_H, kind, role, law, note, number=num)

    flows = spec.get("flows") or []
    for i in range(k - 1):
        (x0, y0), (x1, y1) = pos[i], pos[i + 1]
        label = flows[i] if i < len(flows) else ""
        if abs(y0 - y1) < 1e-6:
            ym = y0 + BOX_H * 0.44
            _arrow(ax, [(x0 + w, ym), (x1, ym)])
            _flow_label(ax, (x0 + w + x1) / 2, ym, label, max_w=GAP - 0.04)
        else:
            xa = x0 + w / 2
            yc = (y0 + y1 + BOX_H) / 2
            xb = x1 + w / 2
            _arrow(ax, [(xa, y0), (xa, yc), (xb, yc), (xb, y1 + BOX_H)])
            _flow_label(ax, (xa + xb) / 2, yc + 0.09, label)

    for i, label in adv:
        x, y = pos[i]
        aw = min(max(min(w, 1.7), 0.075 * len(label) + 0.2), w + GAP * 0.8)
        ax_ = max(MARGIN, min(x + (w - aw) / 2, WIDTH_IN - MARGIN - aw))
        face, edge = PALETTE["adversary"]
        r = i // per_row
        if r == 0:
            ay = row_top[r] + scope_pad + ADV_GAP
            ax.add_patch(FancyBboxPatch((ax_, ay), aw, ADV_H,
                                        boxstyle="round,pad=0,rounding_size=0.05",
                                        fc=face, ec=edge, lw=0.8, zorder=4))
            ax.text(ax_ + aw / 2, ay + ADV_H / 2, label.upper(), ha="center",
                    va="center", fontsize=FS_NOTE - 0.6, color=edge,
                    fontweight="bold", family=FONT, zorder=5)
            xm = x + w * 0.8
            _arrow(ax, [(xm, ay), (xm, y + BOX_H)], color=edge, dashed=True)
        else:
            ay = row_top[r] - BOX_H - SCOPE_LIP - ADV_GAP - ADV_H
            ax.add_patch(FancyBboxPatch((ax_, ay), aw, ADV_H,
                                        boxstyle="round,pad=0,rounding_size=0.05",
                                        fc=face, ec=edge, lw=0.8, zorder=4))
            ax.text(ax_ + aw / 2, ay + ADV_H / 2, label.upper(), ha="center",
                    va="center", fontsize=FS_NOTE - 0.6, color=edge,
                    fontweight="bold", family=FONT, zorder=5)
            xm = x + w * 0.8
            _arrow(ax, [(xm, ay + ADV_H), (xm, y)], color=edge, dashed=True)

    ax.plot([MARGIN, WIDTH_IN - MARGIN], [height - HEADER + 0.05] * 2,
            color=RULE, lw=0.6, zorder=1)
    cover_tag(fig, spec.get("demo"), "synthetic procedure · not a paper figure")
    save(fig, path)


if __name__ == "__main__":
    demo = {
        "stages": [
            ("env", "Declare", "AIBOM: D", "components, tools and capabilities the release claims"),
            ("agent", "Observe", "runtime: R", "capabilities exercised during a run"),
            ("defender", "Compare", "V = R \\ D", "undeclared or denied capabilities"),
            ("defender", "Waive", "w valid(t)", "approved, scoped, time-bounded exceptions"),
        ],
        "flows": ["D", "R", "V", "V minus waived"],
        "output": ("Verdict", "ALLOW | BLOCK", "fail-closed: unknown means block"),
        "scopes": [(2, 4, "release gate (trusted)")],
        "adversary": [(1, "undeclared tool")],
    }
    render(demo, "/tmp/cw/test_fig1.svg")
    print("ok")
