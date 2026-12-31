"""Strict original/candidate logger regression using actual sources and real libc."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shlex
import subprocess
import time

HERE = Path(__file__).resolve().parent
UNITS = ["ipv4/ipv4.c", "../Common/os_port_none.c", "../Common/cpu_endian.c"]
POSITIVE = "POSITIVE=779 HEADER=771 MATRIX=768 READONLY=2 UNALIGNED=1 FORMATTER=8\n"
FALSE = {5: "FALSE_BYTE_ORDER", 6: "FALSE_BITFIELD_ORDER", 7: "FALSE_INPUT_MUTATION", 8: "FALSE_STATIC_PERSISTENCE"}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, data):
    with path.open("x") as stream:
        json.dump(data, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def plan(args):
    raw = shlex.split(args.native_command.read_text())
    rows = []
    for label, root in [("original", args.original), ("candidate", args.candidate)]:
        flags = []
        for flag in raw[1:raw.index("-fsyntax-only")]:
            if flag.startswith("-I"):
                path = Path(flag[2:])
                path = path if path.is_absolute() else args.original / path
                try:
                    path = root.parent / path.relative_to(args.original.parent)
                except ValueError:
                    pass
                flag = "-I" + str(path)
            flags.append(flag)
        for flavor in ["plain", "san"]:
            key = label + "-" + flavor
            options = [*flags, "-O1", "-g", "-fno-omit-frame-pointer", "-fno-builtin-memcpy",
                       "-ffunction-sections", "-fdata-sections", "-Wall", "-Wextra", "-Werror", "-Wno-unused-parameter"]
            if flavor == "san":
                options += ["-fsanitize=address,undefined", "-fno-sanitize-recover=all", "-fno-pie", "-no-pie"]
            sources = [str(root / name) for name in UNITS] + [str(args.fixture)]
            objects = []
            def add(name, argv, role, **extra):
                rows.append({"name": name, "argv": argv, "cwd": str(root), "role": role, "program": key, **extra})
            for index, source in enumerate(sources):
                unit_options=options+(["-Wno-error=format"] if index==0 else [])
                unit = key + "-" + str(index)
                add("M-before-" + unit, ["gcc", *unit_options, "-M", "-MT", "fixture", source], "dependency", unit=unit, when="before")
                if args.prepare_only:
                    add("strict-" + unit, ["gcc", *unit_options, "-fsyntax-only", source], "strict", unit=unit)
                    add("PP-" + unit, ["gcc", *unit_options, "-E", "-P", source], "preprocessing", unit=unit)
                else:
                    obj = args.out / (unit + ".o")
                    objects.append(str(obj))
                    add("compile-" + unit, ["gcc", *unit_options, "-c", source, "-o", str(obj)], "compile", unit=unit)
            if not args.prepare_only:
                binary = args.out / key
                add("link-" + key, ["gcc", *options, *objects, "-Wl,--gc-sections", "-o", str(binary)], "link")
                add("symbols-" + key, ["nm", "--defined-only", str(binary)], "symbols")
                add("dynamic-" + key, ["nm", "-D", str(binary)], "dynamic")
                add("ldd-" + key, ["ldd", str(binary)], "runtime")
                add("positive-" + key, [str(binary)], "positive")
                if flavor == "san":
                    for mode in range(1, 9):
                        add("control-" + key + "-" + str(mode), [str(binary), str(mode)], "control", mode=mode)
            for index, source in enumerate(sources):
                unit_options=options+(["-Wno-error=format"] if index==0 else [])
                unit = key + "-" + str(index)
                add("M-after-" + unit, ["gcc", *unit_options, "-M", "-MT", "fixture", source], "dependency", unit=unit, when="after")
    return rows


def main():
    parser = argparse.ArgumentParser()
    for name in ["original", "candidate", "native_command", "fixture", "out", "runtime_before"]:
        parser.add_argument("--" + name.replace("_", "-"), type=Path, required=True)
    parser.add_argument("--headers", type=Path)
    parser.add_argument("--reuse-preparation", type=Path)
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--plan-only", action="store_true")
    args = parser.parse_args()
    args.fixture = args.fixture.resolve()
    rows = plan(args)
    assert args.reuse_preparation is None, "No historical preparation reuse in this package"
    reuse = []
    assert not reuse or args.prepare_only
    if reuse:
        assert all(r["unit"] in {"original-plain-"+str(i) for i in range(6)} for r in reuse)
    assert len(rows) == (64 if args.prepare_only else 84)
    assert len({r["name"] for r in rows}) == len(rows)
    if args.plan_only:
        print(json.dumps(rows[len(reuse):], indent=2))
        return
    assert not args.out.exists() and "specs" not in args.out.parts
    args.out.mkdir(parents=True)
    save(args.out / "logical-schedule.json", rows)
    save(args.out / "schedule.json", rows[len(reuse):])
    if reuse:
        old_rows=json.loads((args.reuse_preparation/"schedule.json").read_text())
        assert old_rows[:18]==reuse
        save(args.out/"reused-schedule.json",reuse)
    captured = json.loads(args.runtime_before.read_text())
    old_headers = json.loads(args.headers.read_text())["before"] if args.headers else None
    assert args.prepare_only or old_headers is not None
    dependencies = {"before": {}, "after": {}}
    statuses, runtime, positive, controls = [], [], [], []
    for row in rows:
        reused = row in reuse
        directory = args.reuse_preparation if reused else args.out
        log = directory / (row["name"] + ".log")
        if reused:
            assert json.loads((directory/(row["name"]+".argv.json")).read_text())==row
            status=json.loads((directory/(row["name"]+".status.json")).read_text())
            assert status["returncode"]==0 and status["log_sha256"]==sha(log)
            result=subprocess.CompletedProcess(row["argv"],status["returncode"])
        else:
            save(args.out / (row["name"] + ".argv.json"), row)
            started = time.monotonic()
            env = {**os.environ, "ASAN_OPTIONS": "detect_leaks=0:abort_on_error=1", "UBSAN_OPTIONS": "halt_on_error=1:print_stacktrace=1"}
            with log.open("xb") as stream:
                result = subprocess.run(row["argv"], cwd=row["cwd"], stdout=stream, stderr=subprocess.STDOUT, timeout=90, env=env)
            status = {"returncode": result.returncode, "elapsed": time.monotonic()-started, "log_sha256": sha(log)}
            save(args.out / (row["name"] + ".status.json"), status)
        statuses.append({"name": row["name"], **status})
        text = log.read_text(errors="replace")
        role = row["role"]
        if role == "control":
            assert result.returncode not in (0,99) and "CONTROL_RETURNED" not in text
            if row["mode"] in FALSE:
                assert FALSE[row["mode"]] in text and "Assertion" in text
            else:
                assert "ERROR: AddressSanitizer:" in text or "runtime error:" in text
            controls.append({"name": row["name"], "mode": row["mode"], **status})
            continue
        assert result.returncode == 0, row["name"]
        if role in ("strict", "compile", "link"):
            if row.get("unit","").endswith("-0"):
                expected=(HERE/"allowed-ipv4-warnings.txt").read_text()
                project=args.original.parent if row["program"].startswith("original-") else args.candidate.parent
                assert text.replace(str(project),"PROJECT")==expected,(row["name"],"Unexpected compiler diagnostic")
            else:assert not text.strip(), (row["name"], "No warning exception outside exact ipv4.c object")
        elif role == "dependency":
            paths = shlex.split(text.replace("\\\n", " ").split(":",1)[1])
            found = {}
            for name in paths:
                path = Path(name)
                path = (path if path.is_absolute() else Path(row["cwd"]) / path).resolve()
                digest = sha(path)
                assert captured.get(str(path)) == digest, ("Uncaptured consumed header/source", str(path))
                found[str(path)] = digest
            dependencies[row["when"]][row["unit"]] = found
            if old_headers is not None:
                assert found == old_headers[row["unit"]]
        elif role == "positive":
            assert text == POSITIVE
            positive.append({"name": row["name"], **status})
        elif role == "symbols":
            for symbol in ["ipv4DumpHeader", "ipv4AddrToString", "osSuspendAllTasks", "osResumeAllTasks", "swapInt16"]:
                assert re.search(r"\bT\s+" + symbol + r"$", text, re.M), (row["name"], symbol)
            assert "__wrap_" not in text
        elif role == "runtime":
            paths = {Path(p).resolve() for p in re.findall(r"(?:=>\s*)?(/\S+)", text)}
            for path in paths:
                assert path.is_file() and captured.get(str(path)) == sha(path), ("Uncaptured ELF runtime", str(path))
            runtime.append({"program": row["program"], "files": {str(p): sha(p) for p in sorted(paths)}})
    assert dependencies["before"] == dependencies["after"] and len(dependencies["before"]) == 16
    save(args.out / "headers.json", dependencies)
    if args.prepare_only:
        pairs = []
        for flavor in ["plain", "san"]:
            for index in range(4):
                paths = [(args.reuse_preparation if reuse and label=="original" and flavor=="plain" and index<6 else args.out) / ("PP-"+label+"-"+flavor+"-"+str(index)+".log") for label in ["original", "candidate"]]
                values = [p.read_text().replace(str(root.parent), "PROJECT") for p,root in zip(paths,[args.original,args.candidate])]
                assert values[0] == values[1], ("Preprocessing differs", flavor, index)
                pairs.append({"flavor": flavor, "unit": index, "sha256": [sha(p) for p in paths], "equal_after_root_spelling_only": True})
        save(args.out / "preprocessing.json", {"pairs": pairs, "scope": "Actual preprocessor bytes; only original/candidate project-root spellings normalized."})
    save(args.out / "result.json", {"commands": len(rows)-len(reuse), "reused_commands": len(reuse), "headers": 16, "prepare_only": args.prepare_only,
         "positive": positive, "controls": controls, "runtime": runtime,
         "source_units": UNITS, "fixture_sha256": sha(args.fixture),
         "scope": "Three actual source units plus fixture. Exact five known original ipv4.c PRIuSIZE diagnostics retained; all other warnings rejected. No runtime ordinary network callers. No wrapped or substituted providers. Unused sections discarded by linker; general caller/logging-frame closure not claimed. Real-libc stream redirection and byte-backed casts are measured compiler/ABI observations.",
         "reviewed": False, "accepted": False, "certified": False})
    print(json.dumps({"commands": len(rows)-len(reuse), "reused_commands": len(reuse), "positive": len(positive), "controls": len(controls)}))


if __name__ == "__main__":
    main()
