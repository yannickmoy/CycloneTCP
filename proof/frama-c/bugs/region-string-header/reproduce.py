#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Capture the Region/string.h failure and controls; no external provers needed."""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "out")
    args = parser.parse_args()
    output = args.out.resolve()
    output.mkdir(parents=True, exist_ok=True)
    frama_c = os.environ.get("FRAMAC", "frama-c")
    version = subprocess.run([frama_c, "-version"], capture_output=True,
                             text=True, check=True).stdout.strip()
    common = [frama_c, "repro.c", "-machdep", "x86_64", "-wp",
              "-wp-fct", "regionProbe", "-wp-prover", "qed"]
    header = ["-cpp-extra-args=-DINCLUDE_STRING_MODEL"]
    cases = [
        ("region-no-header", ["-wp-model", "Region"], False),
        ("region-with-header", ["-wp-model", "Region", *header], True),
        ("region-logic-with-header", ["-wp-model", "Region", *header,
                                     "-region-logic"], True),
        ("bytes-raw-with-header", ["-wp-model", "Bytes+raw", *header], False),
    ]
    records = []
    for name, options, expect_failure in cases:
        command = common + options
        proc = subprocess.run(command, cwd=ROOT, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, timeout=60)
        log = output / (name + ".log")
        log.write_text(proc.stdout)
        if expect_failure:
            matched = (proc.returncode == 1 and
                       "Attempt to load int without region" in proc.stdout and
                       "__fc_string_axiomatic.h" in proc.stdout and
                       not re.search(r"\[wp\] \d+ goals? scheduled", proc.stdout))
        else:
            totals = re.search(r"Proved goals:\s*(\d+)\s*/\s*(\d+)", proc.stdout)
            matched = (proc.returncode == 0 and totals is not None and
                       int(totals[1]) > 0 and totals[1] == totals[2])
        records.append({"case": name, "argv": command,
                        "exit_code": proc.returncode,
                        "expected_failure": expect_failure,
                        "matches_recorded_behavior": bool(matched),
                        "log": log.name})
        print(f"{name}: exit {proc.returncode}; "
              f"{'matches' if matched else 'DIFFERS FROM'} recorded behavior")
    sources = [ROOT / "repro.c", ROOT / "reproduce.py"]
    metadata = {
        "frama_c_version": version,
        "platform": {"system": platform.system(), "machine": platform.machine()},
        "capture_time_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "cases": records,
        "source_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in sources},
        "log_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                       for p in sorted(output.glob("*.log"))},
    }
    (output / "environment.json").write_text(json.dumps(metadata, indent=2) + "\n")
    return 0 if all(case["matches_recorded_behavior"] for case in records) else 1


if __name__ == "__main__":
    raise SystemExit(main())
