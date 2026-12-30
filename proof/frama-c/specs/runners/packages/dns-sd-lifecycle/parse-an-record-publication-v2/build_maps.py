"""Pin fresh read-only history, captured tests and one-shot local publication.

This program constructs metadata only; it executes no analysis or test command.
"""
from pathlib import Path
import argparse
import hashlib
import json


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, value):
    with path.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--delivery", type=Path, required=True)
    parser.add_argument("--contracts", type=Path, required=True)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    packages = here.parent
    evidence = args.evidence.resolve()
    root = args.root.resolve()
    launcher = packages / "start-stop-audit-v1"
    runtime = packages / "parse-an-record-v1/full_runtime_capture02.py"
    assets = sorted(p for p in packages.glob("parse-an-record-*") if p.is_dir())
    assets += [args.contracts.resolve(), launcher]
    pins = {str(q): sha(q) for d in assets for q in sorted(d.rglob("*")) if q.is_file()}
    assert "PENDING" not in (here / "FINAL_SCOPE.md").read_text()
    compile((here / "publish.py").read_text(), str(here / "publish.py"), "exec")
    compile((here / "preparation_history.py").read_text(), str(here / "preparation_history.py"), "exec")

    def wrapped(name, inner, roots, extra=()):
        mapping = evidence / (name.upper() + "_MAP01.json")
        argv = ["python3", "-B", str(runtime), "--root", str(root), "--out",
                str(evidence / (name + "-full01"))]
        for directory in [here, runtime.parent, launcher, root.parent, *roots]:
            argv += ["--input-root", str(directory)]
        for path in extra:
            argv += ["--config", str(path)]
        argv += ["--config", str(mapping), "--", *inner]
        bound = dict(pins)
        bound.update({str(q): sha(q) for q in extra})
        save(mapping, {"argv": argv, "inner_argv": inner, "pins": bound,
                       "scope": "Read-only metadata or first captured tests; no substantive retry."})

    captures = ["baseline-full01", "preparation-full01", "formal-preparation-full01",
                "native-preparation-full01", "source-audit-full01",
                "reader-preflight-full01", "reader-preflight-full02", "reader-preflight-full03"]
    history = ["python3", "-B", str(here / "preparation_history.py"), "--evidence",
               str(evidence), "--out", str(evidence / "PREPARATION_HISTORY.json")]
    wrapped("history", history, [evidence / c for c in captures],
            sorted(evidence.glob("*MAP*.json")))
    tests = ["python3", "-B", str(here / "publish.py"), "tests", "--root", str(root),
             "--evidence", str(evidence), "--out", str(evidence / "tests01")]
    wrapped("tests", tests, [])
    publication = ["python3", "-B", str(here / "publish.py"), "seal", "--root", str(root),
                   "--evidence", str(evidence), "--out", str(evidence / "publication01"),
                   "--scope", str(here / "FINAL_SCOPE.md"), "--delivery", str(args.delivery.resolve()),
                   "--pins", str(evidence / "PRIOR_ANCHORS.json")]
    for directory in assets:
        publication += ["--assets", str(directory)]
    bindings = dict(pins)
    for name in ["PRIOR_ANCHORS.json", "validation01/result.json", "native-audit01/result.json"]:
        q = evidence / name
        bindings[str(q)] = sha(q)
    save(evidence / "PUBLICATION_MAP01.json", {
        "argv": publication, "pins": bindings,
        "scope": "One-shot self-reviewed seal after closed history/validation/native/tests. No acceptance promotion.",
        "reviewed": False, "accepted": False, "certified": False})
    print(json.dumps({"assets": len(pins), "maps": ["HISTORY_MAP01.json", "TESTS_MAP01.json", "PUBLICATION_MAP01.json"]}))


if __name__ == "__main__":
    main()
