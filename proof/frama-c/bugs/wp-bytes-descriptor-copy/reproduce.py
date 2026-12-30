#!/usr/bin/env python3
"""Run isolated WP comparisons; retain commands, goals, logs and input hashes."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
VARIANTS = {
    "indirect": [],
    "control": ["NO_POINTER_DEPENDENCY"],
    "exact-post": ["EXACT_POST"],
    "source-frame": ["SOURCE_FRAME"],
    "negative": ["NO_POINTER_DEPENDENCY", "NEGATIVE_CONTROL"],
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frama-c", default="frama-c")
    parser.add_argument("--why3-config", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout", type=int, default=5)
    parser.add_argument("--provers", default="alt-ergo,z3,cvc5")
    parser.add_argument("--variants", nargs="+", choices=VARIANTS, default=list(VARIANTS))
    parser.add_argument("--all-goals", action="store_true")
    args = parser.parse_args()
    binary = shutil.which(args.frama_c)
    if not binary:
        parser.error("Frama-C executable not found")
    binary = str(Path(binary).resolve())
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    source = HERE / "repro.c"
    inputs = [source, Path(__file__).resolve()]
    if args.why3_config:
        inputs.append(args.why3_config.resolve())
    hashes = {str(p): sha(p) for p in inputs}
    versions = subprocess.check_output([binary, "-version"], text=True)
    (out / "version.txt").write_text(versions)
    share = subprocess.check_output([binary, "-print-share-path"], text=True).strip()
    for name in ("libc/string.h", "libc/__fc_string_axiomatic.h"):
        header = Path(share) / name
        if header.exists():
            hashes[str(header)] = sha(header)
    (out / "inputs.json").write_text(json.dumps(hashes, indent=2) + "\n")
    summary = {}
    for variant in args.variants:
        run = out / variant
        run.mkdir()
        cmd = [binary, str(source), "-machdep", "x86_64"]
        if args.why3_config:
            cmd += ["-wp-why3-config", str(args.why3_config.resolve())]
        if VARIANTS[variant]:
            cmd += ["-cpp-extra-args=" + " ".join("-D" + d for d in VARIANTS[variant])]
        cmd += ["-generated-spec-mode", "safe", "-then", "-wp", "-wp-rte",
                "-wp-fct", "parse,reproduce" if args.all_goals else "reproduce",
                "-rte-initialized", "parse,reproduce", "-warn-invalid-pointer",
                "-wp-init-const", "-wp-no-init-summarize-array", "-wp-literals",
                "-wp-pruning", "-wp-cache", "none", "-wp-par", "2",
                "-wp-timeout", str(args.timeout), "-wp-script", "init",
                "-wp-session", str(run / "session"),
                "-wp-prover", args.provers, "-wp-no-filter-init", "-wp-print",
                "-wp-model", "Bytes", "-wp-report-json", str(run / "report.json")]
        if not args.all_goals:
            cmd += ["-wp-prop", "copied"]
        (run / "argv.json").write_text(json.dumps(cmd, indent=2) + "\n")
        (run / "command.txt").write_text(shlex.join(cmd) + "\n")
        with (run / "proof.log").open("w") as log:
            result = subprocess.run(cmd, cwd=run, stdout=log, stderr=subprocess.STDOUT,
                                    timeout=600 if args.all_goals else 30 + 4 * args.timeout)
        log = (run / "proof.log").read_text()
        if result.returncode or "[Why3 Error]" in log or "anomaly:" in log:
            raise RuntimeError(f"{variant}: execution/translation failure; inspect {run}")
        goals = json.loads((run / "report.json").read_text())
        scheduled = re.findall(r"\[wp\] (\d+) goals? scheduled", log)
        if not goals or scheduled != [str(len(goals))]:
            raise RuntimeError(f"{variant}: missing/incomplete goal report")
        copied = [g for g in goals if g["property"] == "reproduce_assert_copied"]
        if len(copied) != 1:
            raise RuntimeError(f"{variant}: expected exactly one copy assertion")
        if any(sha(p) != hashes[str(p)] for p in inputs):
            raise RuntimeError("An input changed during the proof run")
        summary[variant] = {"valid": sum(g["passed"] for g in goals), "total": len(goals),
                            "copied": copied[0], "translation_error": False,
                            "inputs_unchanged": True}
        (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(variant, summary[variant]["valid"], "/", len(goals),
              "copied:", copied[0]["verdict"], flush=True)


if __name__ == "__main__":
    main()
