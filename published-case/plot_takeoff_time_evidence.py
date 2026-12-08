"""Render the evidence figure from the adjacent CSV using Matplotlib."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


HERE = Path(__file__).resolve().parent
INK = "#142235"
SECONDARY = "#415167"
BASELINE = "#cbd5e1"
ASSISTED = "#007369"
RULE = "#d7dfe7"


def render():
    with (HERE / "takeoff-time-evidence.csv").open(encoding="utf-8", newline="") as csv_file:
        evidence = {row["id"]: row for row in csv.DictReader(csv_file)}

    figure = plt.figure(figsize=(7.7, 5.5), facecolor="white")
    figure.text(.035, .939, "How long did the takeoffs take?", fontsize=21,
                color=INK, weight="bold")
    figure.text(.035, .885, "One first-time operator completed the first three cases using both tools.",
                color=SECONDARY, fontsize=11)

    bars = figure.add_axes([.385, .406, .44, .415])
    bars.set_xlim(0, 170)
    bars.set_ylim(-.5, 3.5)
    bars.set_yticks([])
    bars.set_xticks([0, 40, 80, 120, 160])
    bars.tick_params(axis="x", length=0, pad=4, labelsize=8, colors=SECONDARY)
    bars.grid(axis="x", color=RULE, linewidth=.6)
    bars.set_axisbelow(True)
    bars.spines[:].set_visible(False)
    bars.set_xlabel("Elapsed time (minutes)", color=SECONDARY, fontsize=9, labelpad=4)
    bars.text(1.09, 1.04, "Time saved", fontsize=9, weight="bold", color=INK,
              transform=bars.transAxes)

    figure.legend(handles=[Patch(facecolor=BASELINE, label="Manual software¹"),
                           Patch(facecolor=ASSISTED, label="Togal.AI")],
                  frameon=False, ncol=2, loc="center left", bbox_to_anchor=(.38, .843),
                  fontsize=9, labelcolor=INK, handlelength=1.05, columnspacing=1.5)

    for case_id, y in [("fire-station", 3), ("hotel", 2), ("ceiling-control", 1), ("classroom", 0)]:
        row = evidence[case_id]
        baseline = float(row["baseline_min"])
        assisted = float(row["assisted_min"])
        time_saved = 100 * (1 - assisted / baseline)
        bars.barh(y + .15, baseline, height=.23, color=BASELINE)
        bars.barh(y - .15, assisted, height=.23, color=ASSISTED)
        bars.text(baseline + 2.3, y + .15, row["baseline_min"], va="center", color=INK, fontsize=9)
        bars.text(assisted + 2.3, y - .15, row["assisted_min"], va="center", color=INK, fontsize=9)
        bars.text(1.09, y, f"≈{time_saved:.0f}%", transform=bars.get_yaxis_transform(),
                  va="center", color=ASSISTED, fontsize=13, weight="bold")

        x = -.795
        y_transform = bars.get_yaxis_transform()
        notes = {
            "fire-station": f"After adjustments · Togal’s {evidence['togal-headline']['reported_saving_high_pct']}% headline",
            "hotel": "Two plans · both tools adjusted",
            "ceiling-control": "Mostly manual · practice may contribute",
            "classroom": "Initial tool assigned by course section",
        }
        bars.text(x, y + .17, row["case"], va="center", transform=y_transform, fontsize=11,
                  color=INK, weight="bold")
        bars.text(x, y - .16, notes[case_id], va="center", transform=y_transform, fontsize=8.7,
                  color=SECONDARY)

    figure.add_artist(plt.Line2D([.035, .965], [.323, .323], color=RULE, linewidth=.8))
    figure.text(.035, .269, "Bobyard’s reported savings", fontsize=13, color=INK, weight="bold")
    marketing = evidence["bobyard-range"]
    elite = evidence["elite"]
    marketing_range = f"{marketing['reported_saving_low_pct']}–{marketing['reported_saving_high_pct']}%"
    elite_baseline = f"{int(elite['baseline_low_min']) // 60}–{int(elite['baseline_high_min']) // 60} hr"
    elite_assisted = f"{elite['assisted_low_min']}–{elite['assisted_high_min']} min"
    figure.text(.035, .212, marketing_range, color=INK, fontsize=13, weight="bold")
    figure.text(.035, .169, "Advertised range · review effort varies", color=SECONDARY, fontsize=9)
    figure.text(.49, .212, f"{elite['reported_saving_high_pct']}%", color=INK, fontsize=13, weight="bold")
    figure.text(.49, .169, f"Elite Landscaping · {elite_baseline} to {elite_assisted}",
                color=SECONDARY, fontsize=9)
    figure.text(.49, .132, "Bobyard-published customer report · review unclear",
                color=SECONDARY, fontsize=9)
    figure.text(.035, .063, "¹ On-Screen Takeoff for the first three cases, Bluebeam for the classroom study.",
                color=SECONDARY, fontsize=9)

    output = HERE / "figures" / "claim-comparison"
    output.parent.mkdir(exist_ok=True)
    figure.savefig(output.with_suffix(".pdf"))
    figure.savefig(output.with_suffix(".png"), dpi=300)
    plt.close(figure)


if __name__ == "__main__":
    render()
