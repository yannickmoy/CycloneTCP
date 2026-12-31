"""Continue only the failed read-only consumption comparison; never rerun parsing."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import os
import re
import sys
from typedef_equivalence import witness, compare, controls


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, data):
    with path.open("x") as stream:
        json.dump(data, stream, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def main():
    parser = argparse.ArgumentParser()
    for name in ["root", "prepared", "capture", "predecessor", "out", "scalar_probe"]:
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    assert not args.out.exists()
    args.out.mkdir(parents=True)
    before = json.loads((args.capture / "inputs-before.json").read_text())
    assert before == json.loads((args.capture / "inputs-after.json").read_text())
    assert json.loads((args.capture / "freeze.json").read_text())["unchanged"]
    assert json.loads((args.capture / "status.json").read_text())["exit"] == 1
    error = (args.capture / "command.log").read_text()
    assert "effective['reference']==effective['imported'] and not effective['bare']" in error
    spec = importlib.util.spec_from_file_location("prior_ntp_preparation", args.predecessor)
    prior = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(prior)
    m = prior.load(args.root)
    prepared = args.prepared
    normalized = {label: (prepared / (label + ".c")).read_text()
                  for label in ["reference", "bare", "imported"]}
    for label in normalized:
        assert json.loads((prepared / (label + "-status.json")).read_text()) == {"returncode": 0, "timeout": False}
    contracts = {}
    body_tokens = {}
    for label, text in normalized.items():
        rows = m.extract(text)
        contracts[label] = {row["function"]: re.sub(r"\s+", " ", row["body"]).strip() for row in rows}
        assert len(rows) == len(contracts[label]), "Duplicate parsed function contracts"
        body_tokens[label] = {}
        for name in prior.TARGETS:
            signatures = list(re.finditer(r"^void\s+" + name + r"\s*\([^;{}]*\)\s*\{", text, re.M))
            assert len(signatures) == 1
            start = signatures[0].end() - 1
            depth, end = 0, None
            for token in m.TOKENS.finditer(text, start):
                if token[0] == "{":
                    depth += 1
                elif token[0] == "}":
                    depth -= 1
                    if depth == 0:
                        end = token.end()
                        break
            assert end is not None
            body_tokens[label][name] = m.c_tokens(text[start:end])
    assert body_tokens["reference"] == body_tokens["bare"] == body_tokens["imported"]
    probe_command = json.loads((args.scalar_probe / 'command.json').read_text())
    expected_argv = json.loads((prepared / 'reference-argv.json').read_text())
    expected_argv['argv'].insert(expected_argv['argv'].index('-print') + 1, '-print-libc')
    expected_argv['argv'][expected_argv['argv'].index('-ocode') + 1] = str(args.scalar_probe / 'full.c')
    expected_argv['argv'][expected_argv['argv'].index('-audit-prepare') + 1] = str(args.scalar_probe / 'audit.json')
    assert probe_command['argv'] == expected_argv['argv'] and probe_command['cwd'] == expected_argv['cwd']
    assert json.loads((args.scalar_probe / 'status.json').read_text()) == {'returncode': 0, 'timeout': False}
    scalar_path = args.scalar_probe / 'full.c'
    assert sha(scalar_path) == json.loads((args.scalar_probe / 'result.json').read_text())['normalized_source_sha256']
    scalar_c = scalar_path.read_text()
    header = args.root / "ntp/ntp_common.h"
    bound = witness(normalized["reference"], normalized["imported"], header.read_text(), scalar_c)
    name = "ntpDumpExtension"
    audit = compare(contracts["reference"][name], contracts["imported"][name], bound)
    negatives = controls(normalized["reference"], normalized["imported"], header.read_text(),
                         contracts["reference"][name], contracts["imported"][name], scalar_c)
    comparisons = dict(contracts["imported"])
    comparisons[name] = contracts["reference"][name]
    assert comparisons == contracts["reference"], "Other effective interface differences remain"
    assert not set(prior.TARGETS) & contracts["bare"].keys()
    assert contracts["bare"] == {k: v for k, v in contracts["reference"].items() if k not in prior.TARGETS}
    source_inputs, changes = {}, []
    for repo in ["CycloneTCP", "Common", "CycloneCRYPTO", "CycloneSSL"]:
        origin = args.root.parent / repo
        for directory, dirs, names in os.walk(origin):
            dirs[:] = [n for n in dirs if not n.startswith("out-") and n not in (".git", ".frama-c", "__pycache__", "fixes", "specs")]
            for filename in names:
                path = Path(directory) / filename
                if path.suffix not in (".c", ".h"):
                    continue
                source_inputs[str(Path(repo) / path.relative_to(origin))] = sha(path)
                assert not re.search(rb"\b" + re.escape(bound["imported_tag"].encode()) + rb"\b", path.read_bytes()), "Generated tag collision in actual original source"
    for filename in ["ntp/ntp_debug.c", "ntp/ntp_debug.h"]:
        original = (args.root / filename).read_text()
        rows = [r for r in m.extract(original) if r["function"] in prior.TARGETS]
        assert len(rows) == len(prior.TARGETS)
        for variant in ["reference", "candidate"]:
            assert m.c_tokens(original) == m.c_tokens((prepared / variant / "CycloneTCP" / filename).read_text())
        changes.append({"path": "CycloneTCP/" + filename, "original_sha256": sha(args.root / filename),
                        "edits": [{"start": r["start"], "end": r["end"], "function": r["function"],
                                   "original_contract": original[r["start"]:r["end"]]} for r in rows],
                        "scope": "Only the two target interfaces replaced/stripped; executable tokens identical."})
    share = Path(json.loads((prepared / "share-path.json").read_text())["path"])
    dependencies = {}
    for label, variant in [("reference", "reference"), ("bare", "candidate"), ("imported", "candidate")]:
        paths = m.stable_dependencies(m.audit_sources(prepared / (label + "-audit.json"), prepared / variant / "CycloneTCP"))
        paths = [share / str(p)[len("/FRAMAC_SHARE/"):] if str(p).startswith("/FRAMAC_SHARE/") else p for p in paths]
        dependencies[label] = {str(p): sha(p) for p in paths}
    normalized_paths = lambda label, variant: sorted(p.replace(str(prepared / variant), "PRIVATE") for p in dependencies[label])
    assert normalized_paths("reference", "reference") == normalized_paths("bare", "candidate") == normalized_paths("imported", "candidate")
    command = json.loads((prepared / "imported-argv.json").read_text())
    argv = command["argv"]
    frontend = argv[1:argv.index("-acsl-import-keep-unused-symbols")]
    sources = argv[argv.index("-acsl-import") + 2:argv.index("-then")]
    assert len(sources) == len(prior.UNITS) == 4
    report = {"source_inputs": source_inputs, "changes": changes,
              "matched_effective_contracts": {n: contracts["imported"][n] for n in prior.TARGETS},
              "comparison_effective_contracts": {n: contracts["reference"][n] for n in prior.TARGETS},
              "all_effective_interfaces": len(comparisons), "unchanged_interfaces_equal": True,
              "candidate_functions": prior.TARGETS, "frontend": frontend, "sources": sources,
              "cwd": command["cwd"], "sidecar": str(prepared / "contracts.acsl"),
              "sidecar_sha256": sha(prepared / "contracts.acsl"), "dependencies": dependencies,
              "root": str(args.root), "view": str(prepared), "original": str(prepared / "reference/CycloneTCP"),
              "typedef_comparison": audit, "negative_controls": negatives, "scalar_typedef_probe": {"path": str(scalar_path), "sha256": sha(scalar_path), "command": probe_command},
              "parsed_outputs": {n: sha(prepared / (n + ".c")) for n in normalized},
              "preserved_failure": {"capture": str(args.capture), "log_sha256": sha(args.capture / "command.log")},
              "reviewed": False, "accepted": False, "certified": False}
    save(args.out / "consumption.json", report)
    save(args.out / "result.json", {"interfaces": len(comparisons), "units": len(sources),
         "negative_controls": len(negatives), "consumption_sha256": sha(args.out / "consumption.json"),
         "scope": "Read-only continuation on exact successful parse outputs; no compiler/analyzer/native rerun, no clause or source mutation."})
    print(json.dumps({"interfaces": len(comparisons), "negative_controls": len(negatives)}))


if __name__ == "__main__":
    main()
