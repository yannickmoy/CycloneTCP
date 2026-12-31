"""Strict original/candidate AddStatic behavior with actual cache/buffer/network/clock bodies."""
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
UNITS = ['ipv4/arp_cache.c', 'core/net_mem.c', '../Common/os_port_none.c', 'ipv4/arp.c', 'core/net.c', 'ipv4/ipv4_misc.c', 'core/ethernet.c', 'core/ethernet_misc.c', 'core/nic.c', '../Common/cpu_endian.c']
POSITIVE = "POSITIVE=287 QUIET=7 EXISTING=216 CREATE=64\n"
FALSE = {9: 'FALSE_ALIAS_SOURCE_PRESERVED', 10: 'FALSE_PENDING_NOT_FREED', 11: 'FALSE_FAILURE_NO_CLOCK', 12: 'FALSE_NOT_PERMANENT', 13: 'FALSE_NULL_SUCCESS'}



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
                    if index==10:add("codegen-"+unit,["gcc",*unit_options,"-c",source,"-o",str(args.out/(unit+".prepare.o"))],"compile",unit=unit)
                else:
                    obj = args.out / (unit + ".o")
                    objects.append(str(obj))
                    add("compile-" + unit, ["gcc", *unit_options, "-c", source, "-o", str(obj)], "compile", unit=unit)
                    if index<10:add("object-symbols-"+unit,["nm","--defined-only",str(obj)],"object-symbols",unit=unit,index=index)
            if not args.prepare_only:
                binary = args.out / key
                add("link-" + key, ["gcc", *options, *objects, "-Wl,--gc-sections", "-Wl,--wrap=osGetSystemTime", "-Wl,--wrap=netBufferFree", "-Wl,--wrap=ethSendFrame", "-Wl,--wrap=ipv4UpdateOutStats", "-o", str(binary)], "link")
                add("symbols-" + key, ["nm", "--defined-only", str(binary)], "symbols")
                add("disassembly-"+key,["objdump","-d",str(binary)],"disassembly")
                add("dynamic-" + key, ["nm", "-D", str(binary)], "dynamic")
                add("ldd-" + key, ["ldd", str(binary)], "runtime")
                add("positive-" + key, [str(binary)], "positive")
                if flavor == "san":
                    for mode in range(1, 14):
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
    parser.add_argument("--reuse-early", type=Path)
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--plan-only", action="store_true")
    args = parser.parse_args()
    args.fixture = args.fixture.resolve()
    rows = plan(args)
    reuse = [r for r in rows if r.get("unit") and not r["unit"].endswith("-10")] if args.reuse_preparation else []
    assert not reuse or args.prepare_only
    if reuse:
        assert len(reuse)==160 and all(not r["unit"].endswith("-10") for r in reuse)
    assert len(rows) == (180 if args.prepare_only else 222)
    assert len({r["name"] for r in rows}) == len(rows)
    if args.plan_only:
        print(json.dumps([r for r in rows if r not in reuse], indent=2))
        return
    assert not args.out.exists() and "specs" not in args.out.parts
    args.out.mkdir(parents=True)
    save(args.out / "logical-schedule.json", rows)
    save(args.out / "schedule.json", [r for r in rows if r not in reuse])
    if reuse:
        old_rows=json.loads((args.reuse_preparation/"logical-schedule.json").read_text())
        old_by_name={r["name"]:r for r in old_rows}
        assert all(old_by_name[r["name"]]==r for r in reuse)
        save(args.out/"reused-schedule.json",reuse)
    captured = json.loads(args.runtime_before.read_text())
    old_headers = json.loads(args.headers.read_text())["before"] if args.headers else None
    assert args.prepare_only or old_headers is not None
    dependencies = {"before": {}, "after": {}}
    statuses, runtime, positive, controls = [], [], [], []
    log_locations, reused_records = {}, []
    for row in rows:
        reused = row in reuse
        directory = args.reuse_preparation if reused else args.out
        if reused and not (directory/(row["name"]+".log")).exists():
            assert args.reuse_early is not None
            early=json.loads((args.reuse_preparation/"reused-schedule.json").read_text())
            assert row in early
            directory=args.reuse_early
        log_locations[row["name"]]=directory/(row["name"]+".log")
        log = directory / (row["name"] + ".log")
        if reused:
            assert json.loads((directory/(row["name"]+".argv.json")).read_text())==row
            status=json.loads((directory/(row["name"]+".status.json")).read_text())
            assert status["returncode"]==0 and status["log_sha256"]==sha(log)
            result=subprocess.CompletedProcess(row["argv"],status["returncode"])
            reused_records.append({"row":row,"log":str(log),"log_sha256":sha(log),"status_path":str(directory/(row["name"]+".status.json")),"status":status,"scope":"Historical successful source-only invocation with identical argv/current input hashes; not executed in this preparation."})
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
            elif row["mode"] in (7,8):
                assert "ABORT_NIC_DISABLE_IRQ" in text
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
            for symbol in ["arpAddStaticEntry","arpCreateEntry","arpFindEntry","arpChangeState","arpSendQueuedPackets","netBufferFree","netBufferAlloc","ethSendFrame","ipv4UpdateOutStats","osGetSystemTime","nicSendPacket","__wrap_osGetSystemTime","__wrap_netBufferFree","__wrap_ethSendFrame","__wrap_ipv4UpdateOutStats"]:
                assert re.search(r"\b[WT]\s+"+symbol+r"$",text,re.M),(row["name"],symbol)
            wrappers=re.findall(r"\b[WT]\s+(__wrap_\w+)$",text,re.M)
            assert set(wrappers)=={"__wrap_osGetSystemTime","__wrap_netBufferFree","__wrap_ethSendFrame","__wrap_ipv4UpdateOutStats"},wrappers
        elif role == "object-symbols":
            selected={0:["arpSendQueuedPackets"],1:["netBufferAlloc","netBufferFree","netBufferGetLength","netBufferAt"],2:["osAllocMem","osFreeMem","osGetSystemTime","osWaitForEvent"],3:["arpAddStaticEntry","arpProcessReply"],4:["netLock","netUnlock"],5:["ipv4UpdateOutStats","ipv4IsBroadcastAddr"],6:["ethSendFrame"],7:["ethEncodeVlanTag","ethUpdateOutStats"],8:["nicSendPacket","nicGetSwitchPort","nicGetVlanId","nicGetVmanId","nicGetPhysicalInterface"],9:["swapInt16"]}[row["index"]]
            for symbol in selected:assert re.search(r"\b[WT]\s+"+symbol+r"$",text,re.M),(row["name"],symbol)
        elif role == "disassembly":
            for symbol in ["arpAddStaticEntry","arpCreateEntry","arpFindEntry","arpChangeState","arpSendQueuedPackets","netBufferFree","ethSendFrame","ipv4UpdateOutStats","nicSendPacket","__wrap_osGetSystemTime","__wrap_netBufferFree","__wrap_ethSendFrame","__wrap_ipv4UpdateOutStats"]:assert "<"+symbol+">:"in text,(row["name"],symbol)
        elif role == "dynamic":
            assert re.search(r"\bU\s+free(?:@|$)",text,re.M)
            assert re.search(r"\bU\s+malloc(?:@|$)",text,re.M)
        elif role == "runtime":
            paths = {Path(p).resolve() for p in re.findall(r"(?:=>\s*)?(/\S+)", text)}
            for path in paths:
                assert path.is_file() and captured.get(str(path)) == sha(path), ("Uncaptured ELF runtime", str(path))
            runtime.append({"program": row["program"], "files": {str(p): sha(p) for p in sorted(paths)}})
    assert dependencies["before"] == dependencies["after"] and len(dependencies["before"]) == 44
    save(args.out / "headers.json", dependencies)
    if args.prepare_only:
        pairs = []
        for flavor in ["plain", "san"]:
            for index in range(11):
                paths = [log_locations["PP-"+label+"-"+flavor+"-"+str(index)] for label in ["original", "candidate"]]
                values = [p.read_text().replace(str(root.parent), "PROJECT") for p,root in zip(paths,[args.original,args.candidate])]
                assert values[0] == values[1], ("Preprocessing differs", flavor, index)
                pairs.append({"flavor": flavor, "unit": index, "sha256": [sha(p) for p in paths], "equal_after_root_spelling_only": True})
        save(args.out / "preprocessing.json", {"pairs": pairs, "scope": "Actual preprocessor bytes; only original/candidate project-root spellings normalized."})
    save(args.out / "reused-records.json",reused_records)
    save(args.out / "result.json", {"commands": len(rows)-len(reuse), "reused_commands": len(reuse), "headers": 44, "prepare_only": args.prepare_only,
         "positive": positive, "controls": controls, "runtime": runtime,
         "source_units": UNITS, "fixture_sha256": sha(args.fixture),
         "scope": "Ten actual source units plus fixture. Strict unused-parameter allowance only; actualM/ELF and original/candidate preprocessing identities. Four exact-type always-delegating observers call actual clock, IPv4 stats, Ethernet send and buffer free. Finite existing states, first-free/all-permanent/eviction borrowed cache slots, typed MAC aliases, readonly MAC and sparse NULL-input early paths. Actual NULL-NIC send error is ignored by AddStatic; no network-success provider or delivery claim. Cache-full error is not heap allocation failure. Real allocator supplies finite pending packets; integer addresses saved before free. Abort-only NIC callback has reached/direct controls. No ordinary caller native theorem; invalid-memory controls are not all excluded by the guarded candidate. Finite clock values do not prove general callback/clock preservation; no randomness/security claim.",
         "reviewed": False, "accepted": False, "certified": False})
    print(json.dumps({"commands": len(rows)-len(reuse), "reused_commands": len(reuse), "positive": len(positive), "controls": len(controls)}))


if __name__ == "__main__":
    main()
