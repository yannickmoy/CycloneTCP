"""Strict original/candidate state transition using actual sources and delegated actual clock."""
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
UNITS = ["ipv4/arp_cache.c", "core/net_mem.c", "../Common/os_port_none.c", "ipv4/arp.c", "core/net.c"]
POSITIVE = "POSITIVE=1646 FIRST=32 PERMANENT=4 MASKS=1024 HOMOGENEOUS=24 TIES=448 WRAP=64 PENDING=48 ALL_PENDING=1 READONLY=1\n"
FALSE = {8:"FALSE_SECOND_EMPTY",9:"FALSE_PERMANENT_AVAILABLE",10:"FALSE_AGE_BEATS_STALE",11:"FALSE_LATER_TIE",12:"FALSE_CLOCK_PRESERVED_AFTER_CLEAR",13:"FALSE_EMPTY_SKIPS_CLOCK",14:"FALSE_LATER_QUEUE_FREED"}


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
                unit_options=options
                unit = key + "-" + str(index)
                add("M-before-" + unit, ["gcc", *unit_options, "-M", "-MT", "fixture", source], "dependency", unit=unit, when="before")
                if args.prepare_only:
                    add("strict-" + unit, ["gcc", *unit_options, "-fsyntax-only", source], "strict", unit=unit)
                    add("PP-" + unit, ["gcc", *unit_options, "-E", "-P", source], "preprocessing", unit=unit)
                    if index==5:add("codegen-"+unit,["gcc",*unit_options,"-c",source,"-o",str(args.out/(unit+".prepare.o"))],"compile",unit=unit)
                else:
                    obj = args.out / (unit + ".o")
                    objects.append(str(obj))
                    add("compile-" + unit, ["gcc", *unit_options, "-c", source, "-o", str(obj)], "compile", unit=unit)
                    if index<5:add("object-symbols-"+unit,["nm","--defined-only",str(obj)],"object-symbols",unit=unit,index=index)
            if not args.prepare_only:
                binary = args.out / key
                add("link-" + key, ["gcc", *options, *objects, "-Wl,--gc-sections", "-Wl,--wrap=osGetSystemTime", "-Wl,--wrap=osFreeMem", "-o", str(binary)], "link")
                add("symbols-" + key, ["nm", "--defined-only", str(binary)], "symbols")
                add("disassembly-"+key,["objdump","-d",str(binary)],"disassembly")
                add("dynamic-" + key, ["nm", "-D", str(binary)], "dynamic")
                add("ldd-" + key, ["ldd", str(binary)], "runtime")
                add("positive-" + key, [str(binary)], "positive")
                if flavor == "san":
                    for mode in range(1, 15):
                        add("control-" + key + "-" + str(mode), [str(binary), str(mode)], "control", mode=mode)
            for index, source in enumerate(sources):
                unit_options=options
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
    reuse = rows[:9] if args.reuse_preparation else []
    assert not reuse or args.prepare_only
    if reuse:
        assert all(r["unit"] in {"original-plain-"+str(i) for i in range(3)} for r in reuse)
    assert len(rows) == (100 if args.prepare_only else 144)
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
        assert old_rows[:9]==reuse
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
            assert not text.strip(), (row["name"],"No compiler diagnostic exception")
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
            for symbol in ["arpCreateEntry", "netBufferFree", "netBufferAlloc", "__wrap_osGetSystemTime", "__wrap_osFreeMem"]:
                assert re.search(r"\bT\s+" + symbol + r"$", text, re.M), (row["name"], symbol)
            for symbol in ["osFreeMem", "osGetSystemTime"]:
                assert re.search(r"\b[WT]\s+" + symbol + r"$", text, re.M), (row["name"], symbol)
            wrappers=re.findall(r"\b[WT]\s+(__wrap_\w+)$",text,re.M)
            assert set(wrappers)=={"__wrap_osGetSystemTime","__wrap_osFreeMem"},wrappers
        elif role == "object-symbols":
            selected={0:["arpCreateEntry","arpFlushQueuedPackets","arpFlushCache","arpChangeState"],1:["netBufferAlloc","netBufferFree","netBufferSetLength","memPoolAlloc","memPoolFree"],2:["osAllocMem","osFreeMem","osGetSystemTime","osAcquireMutex","osReleaseMutex"],3:["arpEnable"],4:["netLock","netUnlock"]}[row["index"]]
            for symbol in selected:assert re.search(r"\b[WT]\s+"+symbol+r"$",text,re.M),(row["name"],symbol)
        elif role == "disassembly":
            for symbol in ["arpCreateEntry","netBufferFree","__wrap_osGetSystemTime","__wrap_osFreeMem"]:assert "<"+symbol+">:"in text,(row["name"],symbol)
        elif role == "dynamic":
            assert re.search(r"\bU\s+free(?:@|$)",text,re.M)
            assert re.search(r"\bU\s+malloc(?:@|$)",text,re.M)
        elif role == "runtime":
            paths = {Path(p).resolve() for p in re.findall(r"(?:=>\s*)?(/\S+)", text)}
            for path in paths:
                assert path.is_file() and captured.get(str(path)) == sha(path), ("Uncaptured ELF runtime", str(path))
            runtime.append({"program": row["program"], "files": {str(p): sha(p) for p in sorted(paths)}})
    assert dependencies["before"] == dependencies["after"] and len(dependencies["before"]) == 24
    save(args.out / "headers.json", dependencies)
    if args.prepare_only:
        pairs = []
        for flavor in ["plain", "san"]:
            for index in range(6):
                paths = [(args.reuse_preparation if reuse and label=="original" and flavor=="plain" and index<3 else args.out) / ("PP-"+label+"-"+flavor+"-"+str(index)+".log") for label in ["original", "candidate"]]
                values = [p.read_text().replace(str(root.parent), "PROJECT") for p,root in zip(paths,[args.original,args.candidate])]
                assert values[0] == values[1], ("Preprocessing differs", flavor, index)
                pairs.append({"flavor": flavor, "unit": index, "sha256": [sha(p) for p in paths], "equal_after_root_spelling_only": True})
        save(args.out / "preprocessing.json", {"pairs": pairs, "scope": "Actual preprocessor bytes; only original/candidate project-root spellings normalized."})
    save(args.out / "result.json", {"commands": len(rows)-len(reuse), "reused_commands": len(reuse), "headers": 24, "prepare_only": args.prepare_only,
         "positive": positive, "controls": controls, "runtime": runtime,
         "source_units": UNITS, "fixture_sha256": sha(args.fixture),
         "scope": "Five actual source units plus fixture; strict diagnostics with unused-parameter allowance only. Two exact-type observers always delegate to actual clock/free bodies. Clock records the actual returned samples and advances the actual volatile counter after the first positive-case sample to test later reads; it never replaces the clock return. This explicit environmental mutation is a finite noRTOS fixture, not a pure-observer or universal-clock theorem. Free records integer addresses before delegation; no post-lifetime pointer-value comparison. Every positive scenario invokes primary arpCreateEntry directly. Independent two-pass state-priority/unsigned-age oracle checks existing borrowed-slot selection, strict tie order, whole selected-slot byte clearing and untouched object bytes. Actual netBufferAlloc supplies pending packets; finite successes are not resource guarantees. Other compiled ARP callers are not exercised by these target API cases. Readonly all-permanent input remains within global candidate readability, while readonly first-empty control violates its guarded destination requirement. Duplicate/borrowed buffers and excess queue count remain admitted by incomplete global target requirements, with cleanup obligations open. Native poisoned storage is not Eva-uninitialized memory, pointer-initialization proof or general ownership/lifetime closure.",
         "reviewed": False, "accepted": False, "certified": False})
    print(json.dumps({"commands": len(rows)-len(reuse), "reused_commands": len(reuse), "positive": len(positive), "controls": len(controls)}))


if __name__ == "__main__":
    main()
