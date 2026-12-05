"""Render the case-specific evidence map from the report's coded claims."""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
STATES = {
    "Measured": ("o", "#176e69"),
    "Reported": ("s", "#345d88"),
    "Target": ("D", "#9a621c"),
    "Open": ("o", "white"),
}


def main():
    with (HERE / "claim-support.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))

    fig, ax = plt.subplots(figsize=(6.55, 2.38))
    fig.subplots_adjust(left=0.012, right=0.995, bottom=0.02, top=0.96)
    ax.set_xlim(0, 1)
    ax.set_ylim(len(rows) - 0.5, -2.15)
    ax.axis("off")

    def mark(status, x, y):
        marker, color = STATES[status]
        ax.scatter(x, y, marker=marker, s=34, facecolor=color,
                   edgecolor="#586775" if status == "Open" else color, linewidth=1.1)

    for x, (status, label) in zip([0.012, 0.235, 0.492, 0.69], [
        ("Measured", "Study measure"), ("Reported", "Practitioner report"),
        ("Target", "Pilot target"), ("Open", "No measured outcome"),
    ]):
        mark(status, x, -1.85)
        ax.text(x + 0.018, -1.85, label, va="center", fontsize=8.2, color="#172f3f")

    columns = (("claim", "Claim or task", 0.032), ("number", "Number in source", 0.344),
               ("open_question", "What remains unknown", 0.60))
    for _, label, x in columns:
        ax.text(x, -0.85, label, va="center", fontsize=8.9, weight="bold", color="#172f3f")

    for y, row in enumerate(rows):
        ax.axhline(y - 0.5, color="#c8d7dc", linewidth=0.6)
        mark(row["status"], 0.012, y)
        for field, _, x in columns:
            ax.text(x, y, row[field], va="center", fontsize=7.95, color="#172f3f")

    for ext in ("pdf", "png"):
        fig.savefig(HERE / "figures" / f"claim-support.{ext}", dpi=300, bbox_inches="tight",
                    pad_inches=0.06, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
