"""Score blind takeoff observations and compare only qualified timed runs."""

import argparse
import csv
import json
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = {"S1": ("simple", "manual"), "S2": ("simple", "assisted"),
        "C1": ("complex", "assisted"), "C2": ("complex", "manual")}
TASKS = {"D": "count", "W": "count", "L1": "length", "L2": "length",
         "A1": "area", "A2": "area"}
STAGES = ("first", "final")
TIME_COLUMNS = ("setup_seconds", "first_pass_seconds", "review_seconds")
KEY_FIELDS = set(RUNS) | {"P"}


def read_rows(path, identity, fields):
    with path.open(newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or set(reader.fieldnames) != set(fields):
            raise ValueError(f"{path.name}: expected columns {', '.join(fields)}")
        rows = {}
        for i, row in enumerate(reader, 2):
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"{path.name}, row {i}: wrong number of columns")
            row = {field: value.strip() for field, value in row.items()}
            key = tuple(row[column] for column in identity)
            if key in rows:
                raise ValueError(f"{path.name}, row {i}: duplicate key {key}")
            rows[key] = row
    return rows


def number(text, name):
    if not text:
        return None
    try:
        value = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"{name}: expected a nonnegative number or a blank") from exc
    if not value.is_finite() or value < 0:
        raise ValueError(f"{name}: expected a finite nonnegative number")
    if not -100 <= value.adjusted() <= 100:
        raise ValueError(f"{name}: number is outside the supported range")
    return value


def read_key(path):
    rows = read_rows(path, ("sheet", "task"), ("sheet", "task", "type", "unit", "reference"))
    expected_keys = {(sheet, task) for sheet in KEY_FIELDS for task in TASKS}
    if rows.keys() != expected_keys:
        raise ValueError("Answer key must contain all benchmark and practice quantities")
    for key, row in rows.items():
        expected_type = TASKS[key[1]]
        unit = {"count": "ea", "length": "m", "area": "m2"}[expected_type]
        reference = number(row["reference"], f"{key} reference")
        if row["type"] != expected_type or row["unit"] != unit or not reference:
            raise ValueError(f"{key}: invalid type, unit, or reference")
        row["reference"] = reference
    return rows


def assess(row, observed):
    reference = row["reference"]
    error = None if observed is None else (observed - reference) * 100 / reference
    passed = error is not None and (error == 0 if row["type"] == "count" else abs(error) <= 5)
    return {
        "sheet": row["sheet"], "task": row["task"], "type": row["type"], "unit": row["unit"],
        "reference": float(reference), "observed": None if observed is None else float(observed),
        "signed_error_percent": None if error is None else float(error),
        "passed": passed,
        "status": "missing" if observed is None else "pass" if passed else "error",
    }


def score(key_path, values_path, times_path=None):
    key = read_key(key_path)
    fields = ("sheet", "task", "first", "final")
    values = read_rows(values_path, ("sheet", "task"), fields)
    if any(sheet not in RUNS or task not in TASKS for sheet, task in values):
        raise ValueError("Observations contain an unknown test sheet or task")
    timing = {}
    if times_path:
        timing = read_rows(times_path, ("sheet",), ("sheet", "tool", *TIME_COLUMNS, "notes"))
        if any(sheet not in RUNS for (sheet,) in timing):
            raise ValueError("Timing contains an unknown test sheet")

    details = []
    summaries = {}
    for sheet, (difficulty, method) in RUNS.items():
        entry = timing.get((sheet,), {})
        phases = {field: number(entry.get(field, ""), f"{sheet} {field}") for field in TIME_COLUMNS}
        if any(value is not None for value in phases.values()) and not entry.get("tool"):
            raise ValueError(f"{sheet}: enter the tool used with the timing")
        timed = all(value is not None for value in phases.values())
        total = sum(phases.values()) if timed else None
        if total is not None and total <= 0:
            raise ValueError(f"{sheet}: total time must be positive")
        run = {
            "difficulty": difficulty, "method": method, "tool": entry.get("tool") or None,
            "notes": entry.get("notes") or None,
            **{field: None if value is None else float(value) for field, value in phases.items()},
            "total_seconds": None if total is None else float(total),
        }
        for stage in STAGES:
            observations = {
                task: number(values.get((sheet, task), {}).get(stage, ""), f"{sheet}/{task} {stage}")
                for task in TASKS
            }
            stage_recorded = any(value is not None for value in observations.values())
            timing_field = "first_pass_seconds" if stage == "first" else "review_seconds"
            if not stage_recorded and phases[timing_field] is None:
                run[stage] = None
                continue
            scored = [assess(key[(sheet, task)], value) for task, value in observations.items()]
            details.extend({"stage": stage, **row} for row in scored)
            statuses = Counter(row["status"] for row in scored)
            run[stage] = {name: statuses[name] for name in ("pass", "error", "missing")}
        summaries[sheet] = run

    pairs = {}
    for difficulty, manual, assisted in (("simple", "S1", "S2"), ("complex", "C2", "C1")):
        baseline, variant = summaries[manual], summaries[assisted]
        passed = all(
            run["total_seconds"] is not None and run["final"] and run["final"]["pass"] == len(TASKS)
            for run in (baseline, variant)
        )
        savings = None
        if passed:
            savings = 100 * (1 - variant["total_seconds"] / baseline["total_seconds"])
        pairs[difficulty] = {"manual": manual, "assisted": assisted, "time_savings_percent": savings}
    return {"runs": summaries, "pairs": pairs, "details": details}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    parser.add_argument("--times", type=Path)
    parser.add_argument("--key", type=Path, default=HERE / "key" / "answer-key.csv")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = score(args.key, args.observations, args.times)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    output = json.dumps(report, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
