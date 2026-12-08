"""Build figures from the original Thurston Hall quantities."""

import csv

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import PercentFormatter

from analyze import HERE, THRESHOLDS, analyze, area_finish_summary, signed_deviation

INK = "#182b3a"
MUTED = "#455a69"
GRID = "#dbe4eb"
EXACT = "#28578b"
CLOSE = "#197863"
FLAGGED = "#ad5831"
OUTPUT = HERE / "figures"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.edgecolor": GRID,
    "xtick.color": MUTED,
    "ytick.color": INK,
    "pdf.fonttype": 42,
})


def save(figure, name):
    for extension in ("png", "pdf"):
        figure.savefig(OUTPUT / f"{name}.{extension}", dpi=300, facecolor="white")
    plt.close(figure)


def area_direction_plot(rows):
    figure, ax = plt.subplots(figsize=(8.4, 2.6))
    figure.subplots_adjust(left=0.10, right=0.98, bottom=0.25, top=0.72)
    figure.text(0.018, 0.89, "Which area quantities need a second look?", size=15, weight="bold")
    figure.text(0.018, 0.78, "Thurston Hall · each bar is one item · shading marks the illustrative ±5% band", color=MUTED)
    ax.axhspan(-5, 5, color="#e4f1eb", zorder=0)
    positions, labels = [], []
    left = 0
    for group in area_finish_summary(rows):
        values = sorted(float(signed_deviation(row)) for row in rows if row["category"] == group["finish"])
        ax.bar(range(left, left + len(values)), values, color=INK, width=0.76, zorder=2)
        positions.append(left + (len(values) - 1) / 2)
        label = group["finish"].split()[0]
        labels.append(f"{label} finishes\n{group['within_5_pct']} of {len(values)} within 5%")
        left += len(values) + 1
    ax.axhline(0, color=INK, linewidth=0.7)
    ax.set_ylabel("Signed difference")
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.set_yticks([-10, -5, 0, 5, 10])
    ax.set_xticks(positions, labels)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    save(figure, "area-direction")


def agreement_plot(rows, groups):
    figure, ax = plt.subplots(figsize=(8.4, 2.8))
    figure.subplots_adjust(left=0.175, right=0.975, bottom=0.32, top=0.64)
    figure.text(0.018, 0.9, "How closely did Togal.AI match?", size=15, weight="bold")
    figure.text(0.018, 0.807, "Thurston Hall takeoff compared with the contractor’s quantities", color=MUTED)
    segments = (("exact", EXACT), ("close", CLOSE), ("flagged", FLAGGED))
    for y, unit in ((1, "EA"), (0, "SF")):
        total = groups[unit]["rows"]
        exact = groups[unit]["exact"]
        within = groups[unit]["within_5_pct"]
        left = 0
        for (label, color), count in zip(segments, (exact, within - exact, total - within)):
            if not count:
                continue
            width = count / total
            ax.barh(y, width, height=0.58, left=left, color=color, edgecolor="white", linewidth=1)
            readable_label = "within 5%" if label == "close" else label
            ax.text(left + width / 2, y, f"{count} {readable_label}", color="white", ha="center",
                    va="center", weight="bold", fontsize=9)
            left += width
    ax.set_yticks([1, 0], [f"Counts ({groups['EA']['rows']})", f"Areas ({groups['SF']['rows']})"])
    ax.set_ylim(-0.5, 1.5)
    ax.set_xlim(0, 1)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
    ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    ax.tick_params(axis="both", length=0)
    ax.spines[["top", "right", "left"]].set_visible(False)
    handles = [
        Patch(facecolor=EXACT, label="Exact match"),
        Patch(facecolor=CLOSE, label="Different by 5% or less"),
        Patch(facecolor=FLAGGED, label="Flagged (more than 5%)"),
    ]
    ax.legend(handles=handles, ncol=3, loc="lower left", bbox_to_anchor=(-0.02, 1.07),
              frameon=False, borderaxespad=0, fontsize=8.4)
    door = next(row for row in rows if row["category"] == "Door Schedule" and row["item"] == "Type G")
    figure.text(0.018, 0.107, f"Flagged example   Type G doors  ·  Contractor {door['contractor']}  ·  Togal.AI {door['togal']}",
                weight="bold", fontsize=9)
    figure.text(0.018, 0.033, "Bars show shares of each group. The single length item differed by more than 10%.",
                color=MUTED, fontsize=8)
    save(figure, "quantity-agreement")


def cutoff_plot(groups):
    figure, ax = plt.subplots(figsize=(8.4, 2.8))
    figure.subplots_adjust(left=0.115, right=0.985, bottom=0.28, top=0.71)
    figure.text(0.018, 0.9, "A stricter cutoff flags more items", size=15, weight="bold")
    figure.text(0.018, 0.807, "An item is flagged when its quantity differs from the contractor’s by more than the cutoff.",
                color=MUTED)
    total = sum(row["rows"] for row in groups.values())
    flagged = [
        sum(row["rows"] - row[f"within_{cutoff}_pct"] for row in groups.values())
        for cutoff in THRESHOLDS
    ]
    colors = [EXACT, FLAGGED, EXACT]
    bars = ax.bar(range(len(THRESHOLDS)), flagged, width=0.45, color=colors, zorder=3)
    for bar, count in zip(bars, flagged):
        ax.text(bar.get_x() + bar.get_width() / 2, count + 0.45, f"{count} of {total}",
                ha="center", va="bottom", weight="bold", fontsize=9)
    ax.set_xticks(range(len(THRESHOLDS)), [f"{cutoff}%" for cutoff in THRESHOLDS])
    ax.set_ylim(0, 16)
    ax.set_yticks([0, 5, 10, 15])
    ax.set_xlabel("Allowed difference")
    ax.set_ylabel("Items flagged")
    ax.grid(axis="y", color=GRID, linewidth=0.7, zorder=0)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="both", length=0)
    count_flags = groups["EA"]["rows"] - groups["EA"]["within_5_pct"]
    area_flags = groups["SF"]["rows"] - groups["SF"]["within_5_pct"]
    length_flags = groups["FT"]["rows"] - groups["FT"]["within_5_pct"]
    figure.text(0.018, 0.032, f"At 5%, the flagged items include {count_flags} counts, {area_flags} areas, and {length_flags} length item.",
                color=MUTED, fontsize=8)
    save(figure, "review-cutoffs")


def main():
    with (HERE / "thurston-hall-table-1.csv").open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    _, summary = analyze(rows)
    groups = {row["unit"]: row for row in summary}
    OUTPUT.mkdir(exist_ok=True)
    area_direction_plot(rows)
    agreement_plot(rows, groups)
    cutoff_plot(groups)


if __name__ == "__main__":
    main()
