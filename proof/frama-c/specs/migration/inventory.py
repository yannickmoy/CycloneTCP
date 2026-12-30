#!/usr/bin/env python3
"""Read-only discovery and migration proposals. No copy/move/archive/delete/apply API."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys

VERSION = 1
IDENTITY = re.compile(r"[^:\n]+\.c:[A-Za-z_]\w*:[1-9]\d*")
HASH = re.compile(r"[0-9a-f]{64}")
METADATA_LIMIT = 64 * 1024 * 1024
CONTRACT_JSON = {"contracts.json", "loops.json", "domains.json", "signatures.json", "stems.json", "units.json", "selection.json", "target-overrides.json", "catalog.json", "publication-manifest.json"}
PROVENANCE_JSON = {"argv.json", "status.json", "freeze.json", "capture-scope.json", "inputs-before.json", "inputs-after.json", "report.json", "results.json", "completed.json", "artifacts.json", "files.json"}
CAPTURE_SCRIPTS = {"full_share_freeze.py", "full_share_freeze_outputs.py", "run_frozen.py"}


def digest(path: Path) -> str:
    """Stat-guarded streaming observation, not a concurrent-filesystem freeze."""
    before = path.stat()
    h = hashlib.sha256()
    with path.open("rb") as stream:
        opened = os.fstat(stream.fileno())
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
        after = os.fstat(stream.fileno())
    final = path.stat()
    key = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
    if not (key(before) == key(opened) == key(after) == key(final)):
        raise RuntimeError(f"input changed while reading: {path}")
    return h.hexdigest()


def metadata(path: Path):
    if path.stat().st_size > METADATA_LIMIT:
        raise ValueError(f"metadata exceeds {METADATA_LIMIT} bytes: {path}")
    before = digest(path)
    value = json.loads(path.read_text())
    if digest(path) != before:
        raise RuntimeError(f"metadata changed while reading: {path}")
    return value, before


def within(path: Path, root: Path) -> bool:
    return path == root or root in path.parents


def identities(report) -> tuple[list[str], list]:
    """Only explicit primary fields; never mine helper goals or arbitrary prose."""
    found, unresolved = set(), []
    if not isinstance(report, dict):
        return [], ["report is not an object"]
    def visit(value):
        if isinstance(value, str):
            (found.add(value) if IDENTITY.fullmatch(value) else unresolved.append(value))
        elif isinstance(value, list):
            for item in value:
                visit(item)
        elif isinstance(value, dict):
            if isinstance(value.get("identity"), str):
                visit(value["identity"])
            elif all(k in value for k in ("source", "function", "occurrence")):
                visit(f"{value['source']}:{value['function']}:{value['occurrence']}")
            else:
                unresolved.append(value)
        elif value is not None:
            unresolved.append(value)
    for key in ("target", "targets", "primary_targets"):
        visit(report.get(key))
    return sorted(found), unresolved


def queue_index(path: Path):
    obj, sha = metadata(path)
    if not isinstance(obj, dict) or not isinstance(obj.get("items"), list):
        raise ValueError("unsupported queue schema; expected object.items list")
    rows = {}
    for row in obj["items"]:
        identity = row.get("identity")
        if not isinstance(identity, str) or not IDENTITY.fullmatch(identity) or identity in rows:
            raise ValueError(f"invalid/duplicate queue identity: {identity!r}")
        rows[identity] = row
    return rows, {"path": str(path), "sha256": sha, "entries": len(rows)}


def review_status(named, reports, queue):
    selected = [{"identity": name, "queue_entry": queue.get(name)} for name in sorted(set(named))]
    flags = [{"path": p, "flags": {k: obj.get(k) for k in ("reviewed", "accepted", "certified")},
              "invalid_flag_types": [k for k in ("reviewed", "accepted", "certified") if k in obj and type(obj[k]) is not bool]}
             for p, obj in reports if isinstance(obj, dict)]
    values = [row["queue_entry"].get("reviewed") if row["queue_entry"] else None for row in selected]
    if not values or any(type(v) is not bool for v in values):
        state = "identity_or_review_status_unresolved"
    elif all(v is True for v in values):
        state = "all_named_primaries_queue_reviewed"
    elif any(v is True for v in values):
        state = "mixed_queue_review_status"
    else:
        state = "unreviewed_lazy_at_review"
    return {"class": state, "targets": selected, "reported_flags": flags,
            "qualification": "Queue review, historical report flags, integration, acceptance and certification are distinct. No proof status is upgraded.",
            "migration_timing": "lazy at review" if state == "unreviewed_lazy_at_review" else "requires profile/source/review reconciliation before migration"}


def classify(relative: Path):
    name = relative.name
    history = any(p == "history" or p.startswith("archive-") for p in relative.parts)
    if name in {"parsed.c", "normalized.c", "preprocessed.c"} or relative.suffix in {".i", ".o", ".sav", ".log", ".csv", ".pdf", ".png", ".pyc"}:
        role, bucket = "raw_or_generated_evidence", "evidence"
    elif name in PROVENANCE_JSON or name.startswith(("completion-manifest", "inputs-", "coordinator-", "worker-result", "result-")):
        role, bucket = "provenance_or_outcome", "evidence"
    elif "original" in relative.parts and relative.suffix in {".c", ".h"}:
        role, bucket = "captured_original_source", "evidence"
    elif relative.suffix in {".py", ".sh"}:
        role, bucket = "runner_candidate", "tools"
    elif name.endswith((".acsl", ".acsl.in")) or name in CONTRACT_JSON or "predicates" in name or relative.suffix == ".patch":
        role, bucket = "specification_candidate", "contracts"
    elif relative.suffix in {".c", ".h"}:
        fixture = name.startswith(("entry", "native", "negative", "false-", "caller", "profile-check"))
        role, bucket = ("fixture_candidate", "tools") if fixture else ("materialized_source_candidate", "contracts")
    elif name == "README.md":
        role, bucket = "workflow_documentation", "tools"
    else:
        role, bucket = "unclassified_provenance", "evidence"
    if history and bucket != "evidence":
        return "historical_semantic_input", "historical"
    return role, bucket


def walk_files(root: Path):
    for directory, dirs, names in os.walk(root, followlinks=False):
        base = Path(directory)
        # Preserve symlink metadata without following the target.
        for name in sorted(dirs):
            if (base / name).is_symlink():
                yield base / name
        dirs[:] = sorted(n for n in dirs if not (base / n).is_symlink() and n != ".git")
        for name in sorted(names):
            yield base / name


def activity(proc: Path = Path("/proc")):
    """Conservative advisory process discovery; explicit exclusions remain available."""
    roots, files, observations, warnings = set(), set(), [], []
    try:
        processes = list(proc.iterdir())
    except OSError as exc:
        return roots, files, [], [str(exc)]
    for directory in processes:
        if not directory.name.isdigit() or int(directory.name) == os.getpid():
            continue
        try:
            argv = [os.fsdecode(x) for x in (directory / "cmdline").read_bytes().split(b"\0") if x]
            if not argv:
                continue
            analyzer = Path(argv[0]).name == "frama-c"
            scripts = [Path(x) for x in argv[1:4] if Path(x).name in CAPTURE_SCRIPTS]
            if not analyzer and not scripts:
                continue
            cwd = (directory / "cwd").resolve(strict=True)
            roots.add(cwd)
            row = {"pid": int(directory.name), "argv": argv, "cwd": str(cwd), "kind": "analyzer" if analyzer else "capture"}
            for script in scripts:
                roots.add((cwd / script).resolve().parent)
            for i, value in enumerate(argv[:-1]):
                if value in {"--input-root", "--out"}:
                    root = (cwd / argv[i + 1]).resolve()
                    roots.add(root)
                    before = root / "inputs-before.json"
                    if value == "--out" and before.is_file():
                        try:
                            captured, sha = metadata(before)
                            if isinstance(captured, dict):
                                files.update(Path(p) for p in captured if isinstance(p, str) and Path(p).is_absolute())
                                row["input_manifest"] = {"path": str(before), "sha256": sha}
                        except (OSError, ValueError, RuntimeError) as exc:
                            row["manifest_warning"] = str(exc)
            observations.append(row)
        except FileNotFoundError:
            continue  # process exited during observation
        except OSError as exc:
            warnings.append(f"pid {directory.name}: {exc}")
    return roots, files, observations, warnings


def expected_hashes(root: Path, excluded_roots=(), excluded_files=()):
    expected, references, warnings = defaultdict(list), [], []
    paths = sorted(set(root.glob("completion-manifest*.json")) | {root / "artifacts.json", root / "completed.json"})
    for path in paths:
        if not path.is_file() or path.is_symlink() or path in excluded_files or any(within(path, p) for p in excluded_roots):
            continue
        try:
            obj, sha = metadata(path)
            entries = obj.get("files", obj) if isinstance(obj, dict) else None
            local, external = 0, 0
            if isinstance(entries, dict):
                for name, value in entries.items():
                    if not isinstance(name, str) or not isinstance(value, str) or not HASH.fullmatch(value):
                        continue
                    target = Path(name)
                    target = target if target.is_absolute() else root / target
                    target = Path(os.path.abspath(target))
                    if within(target, root):
                        expected[str(target)].append({"sha256": value, "manifest": str(path), "manifest_sha256": sha})
                        local += 1
                    else:
                        external += 1
            references.append({"path": str(path), "sha256": sha, "local_entries": local, "external_entries_not_rebased": external})
        except (OSError, ValueError, RuntimeError) as exc:
            warnings.append(str(exc))
    return expected, references, warnings


def incomplete_roots(paths):
    roots = set()
    for path in paths:
        if path.is_symlink():
            continue
        if path.name == "inputs-before.json" and not (path.parent / "inputs-after.json").exists():
            roots.add(path.parent)
        if path.name == "freeze.json":
            try:
                obj, _ = metadata(path)
                if isinstance(obj, dict) and obj.get("unchanged") is False:
                    roots.add(path.parent)
            except (OSError, ValueError, RuntimeError):
                roots.add(path.parent)
    return roots


def inventory(root: Path, named, report_paths, queue, excluded_roots=(), excluded_files=(), hash_mode="sources", contracts_base="proof/frama-c/specs/contracts/packages", tools_base="proof/frama-c/specs/runners/packages", evidence_base=None):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"package is not a directory: {root}")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", root.name) or root.name in {".", ".."}:
        raise ValueError("package name needs a safe explicit directory name")
    paths = list(walk_files(root))
    excluded_roots = set(excluded_roots)
    excluded_files = set(excluded_files)
    inactive_paths = [p for p in paths if p not in excluded_files and not any(within(p, x) for x in excluded_roots)]
    incomplete = incomplete_roots(inactive_paths)
    operator_ids = sorted(set(named))
    reports, refs, unresolved, warnings = [], [], [], []
    for path in report_paths:
        path = path.resolve()
        if path in excluded_files or any(within(path, p) for p in excluded_roots):
            warnings.append(f"active report excluded: {path}")
            continue
        try:
            obj, sha = metadata(path)
            ids, unknown = identities(obj)
            named = list(named) + ids
            unresolved.extend(unknown)
            reports.append((str(path), obj))
            refs.append({"path": str(path), "sha256": sha})
        except (OSError, ValueError, RuntimeError) as exc:
            reference = {"path": str(path), "metadata_error": str(exc)}
            try:
                reference["sha256"] = digest(path)
            except (OSError, RuntimeError) as fingerprint_error:
                reference["fingerprint_error"] = str(fingerprint_error)
            refs.append(reference)
            warnings.append(str(exc))
    # Do not open seals in an active package; manifests can themselves be growing.
    package_active = any(within(root, p) for p in excluded_roots)
    expected, seals, seal_warnings = ({}, [], []) if package_active else expected_hashes(root, excluded_roots, excluded_files)
    warnings.extend(seal_warnings)
    rows, duplicate_hashes = [], defaultdict(list)
    for path in paths:
        relative = path.relative_to(root)
        role, bucket = classify(relative)
        st = path.lstat()
        reasons = []
        if path in excluded_files or any(within(path, p) for p in excluded_roots):
            reasons.append("active_or_explicitly_excluded")
        if any(within(path, p) for p in incomplete):
            reasons.append("incomplete_or_changed_capture")
        row = {"path": str(path), "relative_path": relative.as_posix(), "size": st.st_size, "role": role, "bucket": bucket, "exclusions": reasons, "observed_sha256": None, "declared_hashes": expected.get(str(path), []), "proposed_destination": None}
        if path.is_symlink():
            row.update(role="symlink_requires_review", bucket="manual", link_target=os.readlink(path), exclusions=reasons + ["symlink_not_followed"])
        elif not stat.S_ISREG(st.st_mode):
            row["exclusions"].append("not_a_regular_file")
        elif not reasons:
            if hash_mode == "all" or bucket in {"contracts", "tools", "historical"}:
                try:
                    row["observed_sha256"] = digest(path)
                    duplicate_hashes[row["observed_sha256"]].append(relative.as_posix())
                except (OSError, RuntimeError) as exc:
                    row["exclusions"].append("input_changed_or_unreadable")
                    row["read_error"] = str(exc)
            if row["observed_sha256"] and row["declared_hashes"]:
                row["declared_hash_match"] = all(x["sha256"] == row["observed_sha256"] for x in row["declared_hashes"])
                if not row["declared_hash_match"]:
                    row["exclusions"].append("declared_hash_mismatch_or_revision_conflict")
            if not row["exclusions"]:
                base = contracts_base if bucket == "contracts" else tools_base if bucket == "tools" else evidence_base if bucket == "evidence" else None
                if base is not None:
                    row["proposed_destination"] = str(Path(base) / root.name / relative)
        rows.append(row)
    missing = [{"path": p, "declared_hashes": refs} for p, refs in sorted(expected.items()) if not Path(p).exists() and not Path(p).is_symlink()]
    return {"missing_declared_paths": missing, "package": str(root), "package_id": root.name, "explicit_identity_bindings": operator_ids, "review": review_status(named, reports, queue), "unresolved_primary_fields": unresolved, "report_references": refs, "seal_references": seals, "warnings": warnings, "hash_mode": hash_mode, "hash_qualification": "sources mode does not freshly hash evidence; declared hashes are references, not observed verification. Stat guards are not a filesystem freeze.", "incomplete_capture_roots": sorted(map(str, incomplete)), "files": rows, "counts": dict(Counter(x["bucket"] for x in rows)), "bytes": {b: sum(x["size"] for x in rows if x["bucket"] == b) for b in sorted({x["bucket"] for x in rows})}, "excluded_files": sum(bool(x["exclusions"]) for x in rows), "duplicate_observed_content": [{"sha256": h, "paths": p} for h, p in sorted(duplicate_hashes.items()) if len(p) > 1], "action_authorized": False}


def discover(project: Path, campaigns, queue, queue_ref):
    codebase = project / "proof/frama-c/codebase"
    records = defaultdict(list)
    for identity, row in queue.items():
        if isinstance(row.get("review_record"), str):
            records[row["review_record"]].append(identity)
    linked = []
    for name, names in sorted(records.items()):
        path = Path(name) if Path(name).is_absolute() else codebase / name
        linked.append({"path": str(path), "exists": path.is_file(), "identities": names, "review": review_status(names, [], queue), "artifact_resolution": "queue review-record link only; reusable dependencies require explicit inventory/review"})
    packages = []
    for path in sorted(codebase.glob("parallel-*")):
        if not path.is_dir() or path.is_symlink():
            continue
        reports = [p for p in [path / "worker-result.json", path / "result.json"] if p.is_file() and not p.is_symlink()]
        packages.append({"path": str(path), "report_candidates": list(map(str, reports)), "kind": "integrated_or_staged_parallel_bundle", "review_not_inferred_from_directory": True})
    worker_reports = [str(p) for campaign in campaigns for p in sorted(campaign.glob("worker-*/result*.json"))]
    evidence_directories = [str(p) for p in sorted(codebase.glob("out-*")) if p.is_dir() and not p.is_symlink()]
    return {"evidence_directory_candidates": evidence_directories, "evidence_directory_qualification": "Directory names are discovery hints only: generated fixtures/configs may be semantic inputs. Inventory before any separation; no directory is declared disposable.", "queue": queue_ref, "queue_review_counts": dict(Counter("reviewed_true" if x.get("reviewed") is True else "reviewed_false" if x.get("reviewed") is False else "unknown" for x in queue.values())), "review_record_links": linked, "parallel_packages": packages, "worker_report_candidates": worker_reports, "qualification": "Discovery does not mark bundles reviewed, inspect solver results, follow indirect dependencies or authorize migration. Large/unstructured reports need explicit identity binding."}


def write_new(path: Path, obj, inputs):
    path = path.resolve()
    if any(within(path, p.resolve()) for p in inputs):
        raise ValueError("output must be outside every input package")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x") as stream:
        json.dump(obj, stream, indent=2, ensure_ascii=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    fd = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def tracked_paths(project):
    command = ["git", "-C", str(project), "ls-files", "-z", "--cached"]
    try:
        run = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60, check=False)
        names = {os.fsdecode(x) for x in run.stdout.split(b"\0") if x} if run.returncode == 0 else None
        return names, {"argv": command, "exit": run.returncode, "stdout_sha256": hashlib.sha256(run.stdout).hexdigest(), "stderr": run.stderr.decode(errors="replace"), "qualification": "Read-only index observation; no add/rm/reset/status or index refresh."}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, {"argv": command, "error": str(exc)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["discover", "inventory"])
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--queue", type=Path)
    parser.add_argument("--campaign", type=Path, action="append", default=[])
    parser.add_argument("--package", type=Path, action="append", default=[])
    parser.add_argument("--report", type=Path, action="append", default=[])
    parser.add_argument("--identity", action="append", default=[])
    parser.add_argument("--active-root", type=Path, action="append", default=[])
    parser.add_argument("--hash-mode", choices=["sources", "all"], default="sources")
    parser.add_argument("--contracts-base", default="proof/frama-c/specs/contracts/packages")
    parser.add_argument("--runners-base", "--tools-base", dest="tools_base", default="proof/frama-c/specs/runners/packages")
    parser.add_argument("--evidence-base")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    project = args.project.resolve(strict=True)
    queue, ref = queue_index((args.queue or project / "proof/frama-c/codebase/eva-first-investigation-queue.json").resolve())
    if any(not IDENTITY.fullmatch(x) for x in args.identity):
        parser.error("--identity requires an exact source.c:function:occurrence identity")
    if (args.report or args.identity) and len(args.package) != 1:
        parser.error("explicit reports/identities require exactly one package")
    roots, active_files, processes, activity_warnings = activity()
    roots.update(p.resolve() for p in args.active_root)
    result = {"format_version": VERSION, "created_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "tool": {"path": str(Path(__file__).resolve()), "sha256": digest(Path(__file__))}, "mode": args.mode, "argv": sys.argv[1:] if argv is None else argv, "non_destructive": True, "action_authorized": False, "process_observation": {"processes": processes, "excluded_roots": sorted(map(str, roots)), "captured_input_paths": len(active_files), "warnings": activity_warnings, "qualification": "Advisory point-in-time scan, not a lock. Explicit exclusions and a final quiescent review are required before any later migration."}}
    if args.mode == "discover":
        result["discovery"] = discover(project, args.campaign, queue, ref)
    else:
        if not args.package:
            parser.error("inventory requires --package")
        result["queue"] = ref
        result["packages"] = []
        for package in args.package:
            reports = args.report or [p for p in [package / "worker-result.json", package / "result.json"] if p.is_file() and not p.is_symlink()]
            result["packages"].append(inventory(package, args.identity, reports, queue, roots, active_files, args.hash_mode, args.contracts_base, args.tools_base, args.evidence_base))
        tracked, tracked_ref = tracked_paths(project)
        result["git_index_observation"] = tracked_ref
        destinations = defaultdict(list)
        for package in result["packages"]:
            for row in package["files"]:
                file_path = Path(row["path"])
                row["git_tracked"] = (file_path.relative_to(project).as_posix() in tracked) if tracked is not None and within(file_path, project) else None
                if row["proposed_destination"]:
                    destinations[row["proposed_destination"]].append(row["path"])
        result["destination_collisions"] = {p: v for p, v in destinations.items() if len(v) > 1}
        result["required_gate"] = "Resolve identity/profile/revisions, verify all consumed hashes and closed captures, preserve old seals/paths, prepare runner adapters, check effective merged contracts, and replay both final modes before treating relocated inputs as current evidence. No actions are implemented here."
    write_new(args.out, result, args.package)
    print(json.dumps({"out": str(args.out), "sha256": digest(args.out), "mode": args.mode, "action_authorized": False}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
