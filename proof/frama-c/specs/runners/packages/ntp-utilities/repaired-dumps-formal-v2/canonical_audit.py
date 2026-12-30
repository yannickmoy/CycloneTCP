"""Bind target/helper catalog sites, actual declarations and affected source callers."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import re
import sys

TARGETS = ["ntpDumpExtensions", "ntpDumpPacket"]
HELPERS = ["osSuspendAllTasks", "osResumeAllTasks", "swapInt16", "swapInt32",
           "ntpGetParamName", "debugDisplayArray", "ntpDumpTimestamp",
           "ntpDumpNtsAeadExtension", "ntpDumpExtension", "ipIsMulticastAddr",
           "ipIsBroadcastAddr", "ipCompAddr", "sntpClientCheckResponse", "sntpClientSendRequest"]
NO_INLINE_CONTRACT = {"osSuspendAllTasks", "osResumeAllTasks", "debugDisplayArray"}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    for name in ["root", "catalog", "consumption", "candidate", "out", "comparison_tools"]:
        parser.add_argument("--" + name.replace("_", "-"), type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists()
    sys.path.insert(0, str(args.comparison_tools))
    from typedef_equivalence import witness, compare
    names = set(TARGETS + HELPERS)
    catalog = json.loads(args.catalog.read_text())
    bindings, seen = [], set()
    for entry in catalog["entries"]:
        sites = [s for s in entry["contracts"] if s["function"] in names]
        if not sites:
            continue
        source = args.root.parent / entry["repository"] / entry["source"]
        template = args.catalog.parent / entry["template"]
        assert sha(source) == entry["source_sha256"] and sha(template) == entry["template_sha256"]
        text = source.read_text()
        raw = []
        for site in sites:
            clause = text[site["start"]:site["end"]]
            assert hashlib.sha256(clause.encode()).hexdigest() == site["raw_sha256"]
            seen.add(site["function"])
            raw.append({"site": site, "raw_contract": clause})
        bindings.append({"source": str(source), "source_sha256": sha(source),
                         "template": str(template), "template_sha256": sha(template), "contracts": raw})
    assert names - seen <= NO_INLINE_CONTRACT, (names - seen)
    c = json.loads(args.consumption.read_text())
    assert c["candidate_functions"] == TARGETS
    assert sha(c["sidecar"]) == sha(args.candidate) == c["sidecar_sha256"]
    for group, dependencies in c["dependencies"].items():
        for path, digest in dependencies.items():
            assert sha(path) == digest, (group, path)
    tools = args.root / "proof/frama-c/specs/tools"
    sys.path.insert(0, str(tools))
    spec = importlib.util.spec_from_file_location("checked_importer", tools / "import_contracts.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    view = Path(c["view"])
    texts = {label: (view / (label + ".c")).read_text() for label in ["reference", "bare", "imported"]}
    parsed = {label: {r["function"]: re.sub(r"\s+", " ", r["body"]).strip()
                     for r in m.extract(text)} for label, text in texts.items()}
    bound = witness(texts["reference"], texts["imported"], (args.root / "ntp/ntp_common.h").read_text())
    audit = compare(parsed["reference"][TARGETS[0]], parsed["imported"][TARGETS[0]], bound)
    projected = dict(parsed["imported"])
    projected[TARGETS[0]] = parsed["reference"][TARGETS[0]]
    assert projected == parsed["reference"]
    assert {k: v for k, v in projected.items() if k not in TARGETS} == parsed["bare"]
    assert len(projected) == c["all_effective_interfaces"]
    assert {k: parsed["imported"][k] for k in TARGETS} == c["matched_effective_contracts"]
    actual_definitions = {}
    for name in names:
        signatures = list(re.finditer(r"^[^;{}\n]+\b" + name + r"\s*\([^;{}]*\)\s*\{", texts["imported"], re.M))
        assert len(signatures) == 1, (name, "Actual selected body missing or ambiguous")
        actual_definitions[name] = {"signature": signatures[0][0],
                                    "normalized_source_sha256": sha(view / "imported.c"),
                                    "catalog_contract_present": name in seen}
    callers = []
    inventory_spec = importlib.util.spec_from_file_location("source_inventory", args.root / "proof/frama-c/codebase/inventory.py")
    inventory = importlib.util.module_from_spec(inventory_spec)
    inventory_spec.loader.exec_module(inventory)
    for source in args.root.rglob("*.c"):
        if "proof" in source.parts or "fixes" in source.parts:
            continue
        text = source.read_bytes().decode("latin1")
        definitions = inventory.definitions(text)
        for name in TARGETS:
            for occurrence in re.finditer(r"\b" + name + r"\s*\(", text):
                owners = [f for f in definitions if f["body_start"] < occurrence.start() < f["end"]]
                if not owners:
                    continue
                assert len(owners) == 1
                callers.append({"source": str(source), "sha256": sha(source), "callee": name,
                                "containing_function": owners[0]["name"],
                                "line": text[:occurrence.start()].count("\n") + 1,
                                "scope": "source-location-only; NTS caller chain not analyzed" if source.parts[-2] == "nts" else "actual selected NTP/SNTP source"})
    expected = {("ntpDumpPacket", "ntpDumpExtensions"), ("sntpClientCheckResponse", "ntpDumpPacket"),
                ("sntpClientSendRequest", "ntpDumpPacket")}
    assert expected <= {(x["containing_function"], x["callee"]) for x in callers}
    result = {"catalog": str(args.catalog), "catalog_sha256": sha(args.catalog), "bindings": bindings,
              "functions": sorted(names), "candidate_functions": TARGETS, "candidate_sha256": sha(args.candidate),
              "consumption_sha256": sha(args.consumption), "effective_contracts": c["matched_effective_contracts"],
              "effective_count": c["all_effective_interfaces"], "same_other_interfaces": True,
              "typedef_comparison": audit, "actual_definitions": actual_definitions,
              "missing_original_helper_contracts": sorted(names - seen), "ordinary_source_call_sites": callers,
              "scope": "Candidate publication/consumption only. Existing helper clauses and external stdio remain unresolved assumptions. Source-location-only NTS sites establish no cryptographic or caller-chain claim.",
              "reviewed": False, "accepted": False, "certified": False}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
