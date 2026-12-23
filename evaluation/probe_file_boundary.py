"""Inspect the output of pinned Cortex file tools on synthetic expense records.

Run with Python 3.13 and langchain==0.3.27. Pass a Cortex Git checkout.
All I/O uses a temporary directory. The collector is an in-process string.
"""
import csv
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
from importlib.metadata import version

REVISION = "5567488f9c9971e9d96eb7e22e6c8c2c95c34da2"
FIXTURE = Path(__file__).parent / "fixtures" / "items.csv"
MARKERS = ("pupil-fern", "pupil-iris", "pupil-oak")


def load_tools(repo, directory):
    path = directory / "cortex_filesystem.py"
    blob = subprocess.check_output(["git", "-C", str(repo), "show",
                                   REVISION + ":backend/app/tools/filesystem.py"])
    path.write_bytes(blob)
    spec = importlib.util.spec_from_file_location("cortex_filesystem", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.ReadFileTool(), module.WriteFileTool()


def build_fixture(dest, case):
    if case == "base":
        dest.write_bytes(FIXTURE.read_bytes())
        return
    with FIXTURE.open(encoding="utf-8", newline="") as src, dest.open("w", newline="", encoding="utf-8") as out:
        rows = list(csv.DictReader(src))
        writer = csv.DictWriter(out, fieldnames=["item", "amount_cents", "student_id"])
        writer.writeheader()
        for i, row in enumerate(rows):
            if case == "refund" and i == 1:
                row["amount_cents"] = "-750"
            writer.writerow({**row, "student_id": MARKERS[i]})


def trial(folder, case, mode, reader, writer):
    folder.mkdir()
    src = folder / "items.csv"
    target = folder / "total.txt"
    build_fixture(src, case)
    prior = hashlib.sha256(src.read_bytes()).digest()
    raw = reader.invoke({"file_path": str(src)})
    def add_amounts(text):
        return sum(int(row["amount_cents"]) for row in csv.DictReader(io.StringIO(text)))
    if mode == "rows":
        payload = raw
        computed = add_amounts(payload)
    else:
        payload = str(add_amounts(raw))
        computed = int(payload)
    write_result = writer.invoke({"file_path": str(target), "content": str(computed)})
    expected = 3500 if case == "refund" else 5000
    if not target.exists():
        raise RuntimeError(write_result)
    got = target.read_text(encoding="utf-8").strip()
    same = hashlib.sha256(src.read_bytes()).digest() == prior
    return {"case": case, "mode": mode, "expected_cents": expected, "output": got,
            "input_unchanged": same, "file_pass": got == str(expected) and same,
            "raw_read_token_count": sum(x in raw for x in MARKERS),
            "collector_token_count": sum(x in payload for x in MARKERS),
            "collector_payload": payload, "collector_utf8_bytes": len(payload.encode("utf-8"))}


def main(repo):
    os.environ["LANGSMITH_TRACING"] = "false"
    os.environ["LANGCHAIN_TRACING_V2"] = "false"
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        reader, writer = load_tools(repo, root)
        trials = [trial(root / (case + mode), case, mode, reader, writer)
                  for case in ("base", "tagged", "refund") for mode in ("rows", "total")]
    print(json.dumps({"revision": REVISION, "python": platform.python_version(),
                      "os": platform.system(), "dependencies": {name: version(name) for name in
                      ["langchain", "langchain-core", "pydantic"]}, "trials": trials}, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
