"""Score the real-drawing takeoff trial against a separate reference CSV."""

import argparse
import json
from collections import Counter
from pathlib import Path
from statistics import median

from score import STAGES, TIME_COLUMNS, assess, number, read_rows

DRAWINGS = ("R1", "R2", "R3", "R4")
METHODS = {"M": "manual", "A": "ai-assisted"}
TASKS = {"C1": ("count", "ea"), "C2": ("count", "ea"),
         "L1": ("length", "ft"), "L2": ("length", "ft"),
         "A1": ("area", "ft2"), "A2": ("area", "ft2")}
RUN_FIELDS = (
    "run", "drawing", "operator", "workflow", "tool", *TIME_COLUMNS, "active_seconds",
    "first_extra_count", "first_duplicate_count", "final_extra_count", "final_duplicate_count",
    "notes",
)
QUANTITY_FIELDS = ("run", "task", "first", "final", "first_source", "final_source", "reason")
KEY_FIELDS = ("sheet", "task", "type", "unit", "reference", "reference_evidence")


def read_reference(path):
    reference = read_rows(path, ("sheet", "task"), KEY_FIELDS)
    if reference.keys() != {(drawing, task) for drawing in DRAWINGS for task in TASKS}:
        raise ValueError("Reference must cover all six tasks on each of the four drawings")
    for (drawing, task), item in reference.items():
        value = number(item["reference"], f"{drawing}/{task} reference")
        if not value or (item["type"], item["unit"]) != TASKS[task]:
            raise ValueError(f"{drawing}/{task}: expected a positive reference with the task unit")
        item["reference"] = value
    return reference


def score_stage(run_id, stage, entry, quantities, reference, recorded):
    unlisted = {}
    for field in ("extra", "duplicate"):
        count = number(entry[f"{stage}_{field}_count"], f"{run_id} {stage} {field} count")
        if count is not None and count != count.to_integral_value():
            raise ValueError(f"{run_id} {stage} {field} count must be a whole number")
        unlisted[field] = None if count is None else int(count)

    results = []
    for task in TASKS:
        submitted = quantities[(run_id, task)]
        value = number(submitted[stage], f"{run_id}/{task} {stage}")
        item = assess(reference[(entry["drawing"], task)], value)
        results.append({**item, "source": submitted[f"{stage}_source"], "reason": submitted["reason"]})

    counts = Counter(item["status"] for item in results)
    if not recorded and counts["missing"] == len(TASKS) and all(x is None for x in unlisted.values()):
        return None
    return {
        "matched": counts["pass"],
        "errors": counts["error"],
        "missing": counts["missing"],
        **unlisted,
        "items_with_source": sum(bool(item["source"]) for item in results if item["observed"] is not None),
        "passed": counts["pass"] == len(TASKS) and all(value == 0 for value in unlisted.values()),
        "details": results,
    }


def score(runs_path, quantities_path, key_path):
    reference = read_reference(key_path)
    entries = read_rows(runs_path, ("run",), RUN_FIELDS)
    quantities = read_rows(quantities_path, ("run", "task"), QUANTITY_FIELDS)
    run_ids = {f"{drawing}-{method}" for drawing in DRAWINGS for method in METHODS}
    if entries.keys() != {(run_id,) for run_id in run_ids}:
        raise ValueError("Run log must contain both workflows for all four drawings")
    if quantities.keys() != {(run_id, task) for run_id in run_ids for task in TASKS}:
        raise ValueError("Quantity log must contain all six tasks for each run")

    runs = {}
    for run_id in sorted(run_ids):
        entry = entries[(run_id,)]
        drawing, method = run_id.split("-")
        if entry["drawing"] != drawing or entry["workflow"] != METHODS[method]:
            raise ValueError(f"{run_id}: drawing and workflow must match the supplied template")
        phases = {field: number(entry[field], f"{run_id} {field}") for field in TIME_COLUMNS}
        active = number(entry["active_seconds"], f"{run_id} active_seconds")
        if any(value is not None for value in (*phases.values(), active)) and not entry["tool"]:
            raise ValueError(f"{run_id}: enter the tool used with the timing")
        total = sum(phases.values()) if all(value is not None for value in phases.values()) else None
        if total is not None and (total <= 0 or (active is not None and active > total)):
            raise ValueError(f"{run_id}: total time must be positive and at least the active time")
        runs[run_id] = {
            **{field: entry[field] for field in ("drawing", "operator", "workflow", "tool", "notes")},
            **{field: None if value is None else float(value) for field, value in phases.items()},
            "total_seconds": None if total is None else float(total),
            "active_seconds": None if active is None else float(active),
            **{
                stage: score_stage(run_id, stage, entry, quantities, reference, phases[phase] is not None)
                for stage, phase in zip(STAGES, ("first_pass_seconds", "review_seconds"))
            },
        }

    pairs = {}
    for drawing in DRAWINGS:
        manual, assisted = runs[f"{drawing}-M"], runs[f"{drawing}-A"]
        manual_time, assisted_time = manual["total_seconds"], assisted["total_seconds"]
        eligible = all(run["final"] and run["final"]["passed"] and run["total_seconds"]
                       for run in (manual, assisted))
        pairs[drawing] = {
            "manual_seconds": manual_time,
            "ai_assisted_seconds": assisted_time,
            "paired_seconds_saved": manual_time - assisted_time if eligible else None,
        }
    savings = [pair["paired_seconds_saved"] for pair in pairs.values() if pair["paired_seconds_saved"] is not None]
    return {
        "runs": runs,
        "pairs": pairs,
        "qualified_pairs": len(savings),
        "median_seconds_saved": median(savings) if savings else None,
        "range_seconds_saved": [min(savings), max(savings)] if savings else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("runs", "quantities", "reference"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = json.dumps(score(args.runs, args.quantities, args.reference), indent=2, allow_nan=False) + "\n"
        if args.output:
            args.output.write_text(report, encoding="utf-8")
        else:
            print(report, end="")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
