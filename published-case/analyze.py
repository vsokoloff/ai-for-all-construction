"""Recalculate agreement against contractor takeoff quantities in the published case."""

import csv
from decimal import Decimal
from math import comb
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
UNITS = ("EA", "SF", "FT")
THRESHOLDS = (2, 5, 10)


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def pct(value):
    return f"{value:.2f}"


def signed_deviation(row):
    contractor = Decimal(row["contractor"])
    togal = Decimal(row["togal"])
    if contractor <= 0 or togal < 0:
        raise ValueError(f"Table 1 row {row['paper_row']} has an invalid quantity")
    return (togal - contractor) * 100 / contractor


def analyze(rows):
    details = []
    errors_by_unit = {unit: [] for unit in UNITS}
    for row in rows:
        contractor = Decimal(row["contractor"])
        togal = Decimal(row["togal"])
        error = signed_deviation(row)
        errors_by_unit[row["unit"]].append(error)
        details.append({
            **row,
            "difference_in_source_units": togal - contractor,
            "signed_error_pct": pct(error),
            "absolute_error_pct": pct(abs(error)),
            "flag_at_5_pct": "yes" if abs(error) > 5 else "no",
        })

    summaries = []
    for unit, errors in errors_by_unit.items():
        summaries.append({
            "unit": unit,
            "rows": len(errors),
            "exact": sum(error == 0 for error in errors),
            "below_reference": sum(error < 0 for error in errors),
            "above_reference": sum(error > 0 for error in errors),
            "median_signed_error_pct": pct(median(errors)),
            "median_absolute_error_pct": pct(median(map(abs, errors))),
            **{f"within_{threshold}_pct": sum(abs(error) <= threshold for error in errors)
               for threshold in THRESHOLDS},
        })
    return details, summaries


def area_finish_summary(rows):
    by_finish = {}
    for row in rows:
        if row["unit"] == "SF":
            by_finish.setdefault(row["category"], []).append(signed_deviation(row))
    return [
        {
            "finish": finish,
            "items": len(errors),
            "below_reference": sum(error < 0 for error in errors),
            "within_5_pct": sum(abs(error) <= 5 for error in errors),
            "median_absolute_error_pct": pct(median(map(abs, errors))),
        }
        for finish, errors in by_finish.items()
    ]


def main():
    with (HERE / "thurston-hall-table-1.csv").open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    details, summary = analyze(rows)
    write_csv(HERE / "line-item-results.csv", details)
    write_csv(HERE / "summary-by-unit.csv", summary)
    write_csv(HERE / "area-by-finish.csv", area_finish_summary(rows))
    print("Unit  Items  Exact  Within 2%  Within 5%  Within 10%")
    for row in summary:
        measures = [row[key] for key in ("rows", "exact", "within_2_pct", "within_5_pct", "within_10_pct")]
        print(f"{row['unit']:4}" + "".join(f"{value:>9}" for value in measures))

    areas = next(row for row in summary if row["unit"] == "SF")
    below = areas["below_reference"]
    above = areas["above_reference"]
    non_ties = below + above
    possible = 2 ** non_ties
    lower_side_p = sum(comb(non_ties, k) for k in range(below, non_ties + 1)) / possible
    two_sided_p = min(1, 2 * sum(comb(non_ties, k)
                                for k in range(max(below, above), non_ties + 1)) / possible)
    print(f"Exploratory area sign test ({below}/{non_ties} below among non-ties): "
          f"one-sided p={lower_side_p:.4f}, two-sided p={two_sided_p:.4f}")


if __name__ == "__main__":
    main()
