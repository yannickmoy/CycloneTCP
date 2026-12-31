"""Bind target/helper catalog sites, actual declarations and affected source callers."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import re
import sys

PRIMARY = ['icmpDumpEchoMessage','icmpDumpErrorMessage']
HELPER_CANDIDATES = ['osSuspendAllTasks','osResumeAllTasks']
TARGETS = PRIMARY + HELPER_CANDIDATES
HELPERS = ['osSuspendAllTasks','osResumeAllTasks','swapInt16','icmpProcessEchoRequest','icmpSendErrorMessage']
DIRECT_PROJECT_CALLEES = ['osSuspendAllTasks','osResumeAllTasks','swapInt16']
SELECTED_CALLERS = ['icmpProcessEchoRequest','icmpSendErrorMessage']
CALLER_HELPERS = []
NO_INLINE_CONTRACT = {'osSuspendAllTasks','osResumeAllTasks'}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    for name in ["root", "catalog", "consumption", "candidate", "out", "comparison_tools"]:
        parser.add_argument("--" + name.replace("_", "-"), type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists()
    sys.path.insert(0, str(args.comparison_tools))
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
    view = Path(c.get("normalization", c["view"]))
    texts = {label: (view / (label + ".c")).read_text() for label in ["reference", "bare", "imported"]}
    parsed = {label: {r["function"]: re.sub(r"\s+", " ", r["body"]).strip()
                     for r in m.extract(text)} for label, text in texts.items()}
    audit = {"scope": "Exact effective contract text comparison; no typedef projection."}
    projected = dict(parsed["imported"])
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
    for target in PRIMARY:
        signature=re.search(r'^void\s+'+target+r'\s*\([^;{}]*\)\s*\{',texts['imported'],re.M);assert signature
        start=signature.end()-1;depth=0
        for token in m.TOKENS.finditer(texts['imported'],start):
            if token[0]=='{':depth+=1
            elif token[0]=='}':
                depth-=1
                if depth==0:
                    body=texts['imported'][start:token.end()];break
        else:raise AssertionError('Missing target body end')
        for helper in DIRECT_PROJECT_CALLEES:assert re.search(r'\b'+helper+r'\s*\(',body),(target,helper)
    body_audit=json.loads(Path(c['body_audit']['path']).read_text());assert sha(c['body_audit']['path'])==c['body_audit']['sha256']
    assert set(PRIMARY+DIRECT_PROJECT_CALLEES+SELECTED_CALLERS)<=set(body_audit['selected_exact'])
    callers = []
    inventory_spec = importlib.util.spec_from_file_location("source_inventory", args.root / "proof/frama-c/codebase/inventory.py")
    inventory = importlib.util.module_from_spec(inventory_spec)
    inventory_spec.loader.exec_module(inventory)
    for source in args.root.rglob("*.c"):
        if "proof" in source.parts or "fixes" in source.parts:
            continue
        text = source.read_bytes().decode("latin1")
        definitions = inventory.definitions(text)
        for name in PRIMARY:
            for occurrence in re.finditer(r"\b" + name + r"\s*\(", text):
                owners = [f for f in definitions if f["body_start"] < occurrence.start() < f["end"]]
                if not owners:
                    continue
                assert len(owners) == 1
                callers.append({"source": str(source), "sha256": sha(source), "callee": name,
                                "containing_function": owners[0]["name"],
                                "line": text[:occurrence.start()].count("\n") + 1,
                                "scope": "Source-location only; selected same-TU callers retain unresolved network/stdio dependencies; outer icmpProcessMessage remains source-only"})
    expected = {('icmpProcessEchoRequest','icmpDumpEchoMessage'),('icmpSendErrorMessage','icmpDumpErrorMessage')}
    assert expected <= {(x["containing_function"], x["callee"]) for x in callers}
    normalized_consumers=[]
    for function in inventory.definitions(texts['imported']):
        body=texts['imported'][function['body_start']:function['end']]
        for helper in HELPER_CANDIDATES:
            if re.search(r'\b'+helper+r'\s*\(',body):normalized_consumers.append({'caller':function['name'],'callee':helper})
    macro=args.root.parent/'Common/debug.h'
    result = {"catalog": str(args.catalog), "catalog_sha256": sha(args.catalog), "bindings": bindings,
              "functions": sorted(names), "direct_project_callees": DIRECT_PROJECT_CALLEES, "selected_ordinary_callers": SELECTED_CALLERS, "caller_dependency_functions": CALLER_HELPERS, "standard_library_hypotheses": ["fprintf and the frontend-generated variadic interfaces"], "candidate_functions": TARGETS, "primary_functions": PRIMARY, "helper_candidate_functions": HELPER_CANDIDATES, "candidate_sha256": sha(args.candidate),
              "consumption_sha256": sha(args.consumption), "effective_contracts": c["matched_effective_contracts"],
              "effective_count": c["all_effective_interfaces"], "same_other_interfaces": True,
              "typedef_comparison": audit, "actual_definitions": actual_definitions,
              "missing_original_helper_contracts": sorted(names - seen), "ordinary_source_call_sites": callers,
              "helper_candidate_consumers": {"selected_normalized_program": normalized_consumers, "macro_source": str(macro), "macro_sha256": sha(macro), "scope": "Includes actual expanded consumers in selected program. Other TRACE macro consumers outside this program require fresh profile revalidation if root publishes these scoped helper candidates; no global acceptance or exhaustive macro-user claim."}, "body_audit": c["body_audit"], "scope": "Candidate publication/consumption only. New empty noRTOS helper candidates require independent checks; existing swap/stdio clauses remain unresolved assumptions. Outer icmpProcessMessage is source-only; its isolated normalized logging block formatting difference is retained. Selected direct network callers remain incomplete scopes.",
              "reviewed": False, "accepted": False, "certified": False}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
