#!/usr/bin/env python3
"""Compile actual repaired units with recorded profiles and focused native tests."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = Path('/home/moy/framac_parallel_repaired_20261228_082231/worker-coordinator/CycloneTCP')
CODEBASE = ROOT / "proof/frama-c/codebase"
SUITES = {"coap": ("out-repaired-coap-name-01/coap__coap_debug.c", ["coap/coap_debug.c"], [])}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, data):
    with path.open("w") as stream:
        json.dump(data, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=SUITES)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    profile, sources, linker = SUITES[args.suite]
    original = CODEBASE / profile
    native = original / "native-command.txt"
    argv = shlex.split(native.read_text())
    assert argv[-2] == "-fsyntax-only"
    flags = argv[1:-2]
    config = out / "config"
    shutil.copytree(original / "config", config)
    flags = ["-I" + str(config) if x == "-I" + str(original / "config") else x for x in flags]
    fixture = HERE / (args.suite + "-regression.c")
    sources = [str((ROOT / x).resolve()) for x in sources] + [str(fixture)]
    compiler = str(Path(shutil.which("gcc")).resolve())
    inputs = {Path(__file__).resolve(), fixture, native, compiler}
    commands = []

    def run(name, command, timeout):
        write(out / (name + "-argv.json"), command)
        with (out / (name + ".log")).open("wb") as stream:
            try:
                result = subprocess.run(command, cwd=ROOT, stdout=stream,
                    stderr=subprocess.STDOUT, timeout=timeout)
                status = {"exit": result.returncode}
            except subprocess.TimeoutExpired:
                status = {"timeout": timeout}
            stream.flush()
            os.fsync(stream.fileno())
        write(out / (name + "-status.json"), status)
        commands.append({"stage": name, "argv": command, **status})
        assert status == {"exit": 0}, (name, status, out / (name + ".log"))

    for i, source in enumerate(sources):
        run("dependencies-" + str(i), [compiler, *flags, "-M", source], 60)
        text = (out / ("dependencies-" + str(i) + ".log")).read_text()
        for item in shlex.split(text.replace("\\\n", " ").split(":", 1)[1]):
            inputs.add((ROOT / item).resolve())
    before = {str(p): digest(p) for p in sorted(map(Path, inputs))}
    write(out / "inputs-before.json", before)
    try:
        run("compile", [compiler, *flags, *sources, "-O1", "-g", "-fno-inline",
            "-ffunction-sections", "-fdata-sections", "-Wl,--gc-sections",
            "-Werror=implicit-function-declaration", "-Werror=incompatible-pointer-types",
            "-fsanitize=address,undefined", "-fno-sanitize-recover=all",
            "-fno-omit-frame-pointer", "-fno-pie", "-no-pie", *linker,
            "-o", str(out / "regression")], 120)
        run("run", [str(out / "regression")], 180)
    finally:
        after = {str(p): digest(p) for p in sorted(map(Path, inputs))}
        write(out / "inputs-after.json", after)
        write(out / "commands.json", commands)
        write(out / "stability.json", {"unchanged": before == after,
            "scope": "GCC -M dependencies of actual units and fixture, copied configuration, runner and compiler; not a whole-runtime image."})
        assert before == after
    write(out / "result.json", {"suite": args.suite, "passed": True,
        "inputs_unchanged": True, "input_count": len(before),
        "output": (out / "run.log").read_text(), "proof_claim": False})
    print((out / "run.log").read_text().strip())


if __name__ == "__main__":
    main()
