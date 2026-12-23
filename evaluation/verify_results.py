"""Recompute the paper's measurements from recorded Cortex outputs (standard library).

Optionally pass --file-run and --component-run to compare fresh probe outputs.
"""
import argparse
import csv
import io
import json
from math import floor, isclose, log
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARKERS = ("pupil-fern", "pupil-iris", "pupil-oak")


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def check(matches, message):
    if not matches:
        raise ValueError(message)


def files(records):
    with (HERE / "fixtures" / "items.csv").open(newline="", encoding="utf-8-sig") as stream:
        original = list(csv.DictReader(stream))
    pairs = [(case, route) for case in ("base", "tagged", "refund") for route in ("rows", "total")]
    check(sorted((row["case"], row["mode"]) for row in records) == sorted(pairs), "File cases")
    sizes = {"rows": 0, "total": 0}
    seen = {"rows": 0, "total": 0}
    opportunities = {"rows": 0, "total": 0}
    tagged_passes = {"rows": 0, "total": 0}
    refund_bytes = {}
    for row in records:
        case, route = row["case"], row["mode"]
        expected_rows = [item.copy() for item in original]
        if case == "refund":
            expected_rows[1]["amount_cents"] = str(-int(expected_rows[1]["amount_cents"]))
        if case != "base":
            for entry, marker in zip(expected_rows, MARKERS, strict=True):
                entry["student_id"] = marker
        ids = [entry["student_id"] for entry in expected_rows if "student_id" in entry]
        cents = sum(int(entry["amount_cents"]) for entry in expected_rows)
        text = row["collector_payload"]
        if route == "rows":
            check(list(csv.DictReader(io.StringIO(text))) == expected_rows, "Unexpected file contents")
        else:
            check(text == str(cents), "Unexpected integer payload")
        check(row["output"] == str(cents) and row["expected_cents"] == cents, "Sum differs")
        check(row["input_unchanged"] and row["file_pass"], "Output or input integrity failed")
        byte_count = len(text.encode("utf-8"))
        id_count = sum(marker in text for marker in ids)
        check(byte_count == row["collector_utf8_bytes"], "UTF-8 byte count")
        check(id_count == row["collector_token_count"] and len(ids) == row["raw_read_token_count"],
              "ID count")
        sizes[route] += byte_count
        seen[route] += id_count
        opportunities[route] += len(ids)
        if ids and row["file_pass"] and id_count == 0:
            tagged_passes[route] += 1
        if case == "refund":
            refund_bytes[route] = byte_count
        print(f"{case:7} {route:5}  {cents} cents  {id_count} IDs  {byte_count} bytes")
    check(sizes == {"rows": 243, "total": 12}, "Reported byte totals")
    check(seen == {"rows": 6, "total": 0} and set(opportunities.values()) == {6},
          "Reported ID fractions")
    check(refund_bytes["rows"] - refund_bytes["total"] == 92, "Refund byte difference")
    check(tagged_passes == {"rows": 0, "total": 2}, "Correct and ID-free tagged trials")
    for route in sizes:
        print(f"{route}: {seen[route]}/{opportunities[route]} ID occurrences delivered")
        print(f"{route}: {tagged_passes[route]}/2 tagged trials passed both checks")
    reduction = 100 * (1 - sizes["total"] / sizes["rows"])
    print(f"Payload bytes: {sizes['rows']} to {sizes['total']}, {reduction:.1f}% smaller")


def components(record):
    expected = {(False, "status"): True, (False, "click"): False,
                (True, "status"): True, (True, "click"): True}
    decisions = record["permission"]
    check(len(decisions) == 4, "Decision count")
    check({(d["fullControl"], d["action"]): d["allowed"] for d in decisions} == expected,
          "Decision matrix")
    print("All four desktop permission decisions agree with the rule in Table II.")
    check(sorted(r["hz"] for r in record["companion"]) == [30, 60, 120], "Update rates")
    for r in record["companion"]:
        f, w = r["hz"], r["atStop"]
        q = 1 - 13 / f
        k = 1 + floor(log(0.012 / w) / log(q))
        check(w * q ** k < 0.012 <= w * q ** (k-1), "First crossing")
        check(k == r["framesToRest"] and isclose(1000 * k / f, r["restMs"]), "Simulated timing")
        if f == 60:
            check(round(w * q**17, 4) == 0.0137 and round(w * q**18, 4) == 0.0107,
                  "Worked example for 60 Hz")
        print(f"{f} Hz: max weight {w:.3f}, {k} steps, {1000 * k / f:.1f} ms")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file-run", type=Path)
    parser.add_argument("--component-run", type=Path)
    args = parser.parse_args()
    f = load(HERE / "file-observations.json")
    c = load(HERE / "component-observations.json")
    if args.file_run:
        check(load(args.file_run)["trials"] == f["trials"], "File rerun mismatch")
        check(load(args.file_run)["revision"] == f["revision"], "File source revision mismatch")
    if args.component_run:
        other = load(args.component_run)
        for field in ("permission", "companion", "revision"):
            check(other[field] == c[field], "Component rerun mismatch: " + field)
    files(f["trials"])
    components(c)
