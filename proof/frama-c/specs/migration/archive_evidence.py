#!/usr/bin/env python3
"""Plan/apply/verify/rollback local evidence moves; never modify the Git index.

Selection is explicit. No history rewriting, Git removal, remote access, or
automatic retry is implemented. An interrupted apply requires inspection and
explicit rollback. Whole bundles include their untracked companions.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import subprocess
import sys
from datetime import datetime, timezone


def fail(message):
    raise ValueError(message)


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def fsync_dir(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def mkdirs(path):
    path = Path(path)
    if path.exists():
        if not path.is_dir() or path.is_symlink():
            fail("unsafe directory: " + str(path))
        return
    mkdirs(path.parent)
    path.mkdir()
    fsync_dir(path.parent)
    fsync_dir(path)


def write_new(path, data):
    path = Path(path)
    mkdirs(path.parent)
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    fsync_dir(path.parent)


def json_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def put_json(path, value):
    write_new(path, json_bytes(value))


def load(path):
    return json.loads(Path(path).read_text())


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def git_path(repo, name):
    value = Path(os.fsdecode(git(repo, "rev-parse", "--git-path", name).strip()))
    return value if value.is_absolute() else repo / value


def index_identity(repo):
    path = git_path(repo, "index")
    return {"path": str(path), "sha256": digest(path) if path.exists() else None}


def tracked_paths(repo):
    raw = git(repo, "ls-files", "--cached", "-z")
    paths = [os.fsdecode(p) for p in raw.split(b"\0") if p]
    if len(paths) != len(set(paths)):
        fail("unmerged/duplicate Git paths; resolve before planning")
    return raw, set(paths)


def safe_rel(value):
    if not isinstance(value, str) or not value or any(c in value for c in "\r\n\0"):
        fail("invalid relative path")
    p = PurePosixPath(value)
    if p.is_absolute() or str(p) != value or any(x in (".", "..") for x in p.parts):
        fail("noncanonical relative path: " + value)
    if any(x in (".git", "specs") or x.startswith("out-") for x in p.parts):
        fail("protected path: " + value)
    if p.parts[:2] == ("proof", "frama-c") and (
            len(p.parts) >= 3 and p.parts[2].startswith("out") or
            len(p.parts) >= 4 and p.parts[2] == "codebase" and p.parts[3].startswith("out")):
        fail("protected top-level output: " + value)
    return p


def no_symlink_ancestors(path, stop):
    current = path
    while current != stop:
        if current.is_symlink():
            fail("symlink in source/destination ancestry: " + str(current))
        if current.parent == current:
            fail("path outside expected root")
        current = current.parent
    if stop.is_symlink():
        fail("symlink root")


def file_record(path):
    before = path.stat(follow_symlinks=False)
    if not stat.S_ISREG(before.st_mode):
        fail("not a regular file: " + str(path))
    value = {"sha256": digest(path), "bytes": before.st_size,
             "mode": stat.S_IMODE(before.st_mode), "mtime_ns": before.st_mtime_ns}
    after = path.stat(follow_symlinks=False)
    if (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns,
        before.st_ctime_ns) != (after.st_dev, after.st_ino, after.st_size,
                              after.st_mtime_ns, after.st_ctime_ns):
        fail("file changed while hashing: " + str(path))
    return value


def snapshot(path):
    if path.is_symlink():
        fail("source symlink: " + str(path))
    if path.is_file():
        return {"kind": "file", "files": {"": file_record(path)}, "directories": {}}
    if not path.is_dir():
        fail("missing or special source: " + str(path))
    files, directories = {}, {}
    for root, dirs, names in os.walk(path, followlinks=False):
        root = Path(root)
        relative = root.relative_to(path).as_posix()
        directories[relative] = stat.S_IMODE(root.stat().st_mode)
        for name in sorted(dirs + names):
            entry = root / name
            if entry.is_symlink():
                fail("internal symlink: " + str(entry))
            if name in names:
                files[entry.relative_to(path).as_posix()] = file_record(entry)
    return {"kind": "directory", "files": files, "directories": directories}


def selected_path(unit, member):
    return unit if member == "" else unit + "/" + member


def check_selection(repo, selection, tracked):
    units = selection["units"]
    seen = []
    permitted_nested = set(selection.get("permitted_nested_out_dirs", []))
    actual_nested = set()
    migration_path = repo / "proof/frama-c/specs/migration/MIGRATION_STATUS.json"
    migration = load(migration_path)
    allowed_bundles = {x["path"] for x in migration["bundles"]}
    pins = {str(migration_path): digest(migration_path)}
    for item in units:
        rel = str(safe_rel(item["path"]))
        if any(rel == old or rel.startswith(old + "/") or old.startswith(rel + "/") for old in seen):
            fail("overlapping selection: " + rel)
        seen.append(rel)
        source = repo / rel
        no_symlink_ancestors(source, repo)
        kind = item["kind"]
        if kind == "bundle":
            if rel not in allowed_bundles or not source.is_dir():
                fail("bundle absent from durable migration inventory: " + rel)
        elif kind == "report":
            if (source.parent not in (repo, repo / "proof/frama-c", repo / "proof/frama-c/codebase")
                    or not source.name.endswith(("-results.json", "-diagnostics.json", ".log"))
                    or rel not in tracked or not source.is_file() or source.stat().st_size < 1024 * 1024):
                fail("not an eligible bulky tracked report: " + rel)
        elif kind == "sealed_evidence":
            seal_rel = str(safe_rel(item["seal"]))
            seal = repo / seal_rel
            no_symlink_ancestors(seal, repo)
            pins[str(seal)] = digest(seal)
            expected = load(seal)["files"]
            if not isinstance(expected, dict) or not source.is_dir():
                fail("unsupported seal/directory")
            count = 0
            for path in source.rglob("*"):
                if path.is_file():
                    if path.suffix not in (".json", ".log", ".csv", ".sav", ".txt"):
                        fail("mixed source/tool evidence directory: " + str(path))
                    key = path.relative_to(seal.parent).as_posix()
                    if expected.get(key) != digest(path):
                        fail("seal mismatch: " + str(path))
                    count += 1
            if count == 0:
                fail("empty sealed directory")
        else:
            fail("unknown selection kind")
        if source.is_dir():
            for root, dirs, _ in os.walk(source, followlinks=False):
                for name in dirs:
                    relative = (Path(root) / name).relative_to(repo).as_posix()
                    if name in ("specs", ".git"):
                        fail("protected descendant: " + relative)
                    if name.startswith("out-"):
                        if kind != "bundle" or relative not in permitted_nested:
                            fail("nested output lacks explicit intact-bundle exception: " + relative)
                        actual_nested.add(relative)
    if not units:
        fail("empty selection")
    if actual_nested != permitted_nested:
        fail("nested-output exceptions do not match exact selected descendants")
    return pins


def make_plan(repo, archive, selection_path, output):
    repo, archive = Path(repo).resolve(), Path(archive).absolute()
    if archive == repo or repo in archive.parents or archive in repo.parents:
        fail("archive must be external and disjoint")
    no_symlink_ancestors(archive, Path(archive.anchor))
    if archive.exists():
        fail("archive destination already exists")
    if not archive.parent.is_dir() or archive.parent.stat().st_dev != repo.stat().st_dev:
        fail("same-filesystem existing archive parent required; no copy/delete fallback")
    before = index_identity(repo)
    raw, tracked = tracked_paths(repo)
    selection = load(selection_path)
    pins = check_selection(repo, selection, tracked)
    units, chosen = [], []
    for item in selection["units"]:
        tree = snapshot(repo / item["path"])
        unit = dict(item, snapshot=tree)
        units.append(unit)
        chosen.extend(selected_path(item["path"], name) for name in tree["files"]
                      if selected_path(item["path"], name) in tracked)
    if not chosen:
        fail("no tracked evidence selected")
    if before != index_identity(repo) or raw != tracked_paths(repo)[0]:
        fail("Git index changed while planning")
    plan = {"format_version": 1, "created_utc": datetime.now(timezone.utc).isoformat(),
            "repo": str(repo), "archive": str(archive), "index": before,
            "tracked_paths_sha256": sha_bytes(raw), "selection": str(Path(selection_path).resolve()),
            "selection_sha256": digest(selection_path), "tool_sha256": digest(__file__),
            "pins": pins, "units": units, "tracked_selected": sorted(chosen),
            "permitted_nested_out_dirs": sorted(selection.get("permitted_nested_out_dirs", [])),
            "counts": {"units": len(units), "files": sum(len(x["snapshot"]["files"]) for x in units),
                       "bytes": sum(f["bytes"] for x in units for f in x["snapshot"]["files"].values()),
                       "tracked_files": len(chosen)},
            "reviewed": False, "accepted": False, "certified": False,
            "qualifications": ["Physical relocation, not proof acceptance or replay equivalence.",
                               "Absolute symlinks are local; Git history and index remain unchanged.",
                               "Scripts resolving __file__ may need lazy-review replay adapters."]}
    put_json(output, plan)
    return plan["counts"]


def verify_pins(plan):
    if digest(__file__) != plan["tool_sha256"]:
        fail("archive tool differs from planned bytes")
    if digest(plan["selection"]) != plan["selection_sha256"]:
        fail("selection changed")
    for path, expected in plan["pins"].items():
        if digest(path) != expected:
            fail("pinned input changed: " + path)
    repo = Path(plan["repo"])
    if index_identity(repo) != plan["index"] or sha_bytes(tracked_paths(repo)[0]) != plan["tracked_paths_sha256"]:
        fail("Git index/tracked paths changed")


def check_tree(path, expected):
    if snapshot(path) != expected:
        fail("tree changed: " + str(path))


def journal(archive, event, **values):
    record = dict(event=event, utc=datetime.now(timezone.utc).isoformat(), **values)
    path = archive / "metadata/journal.jsonl"
    with path.open("ab") as stream:
        stream.write(json_bytes(record).replace(b"\n", b" ") + b"\n")
        stream.flush()
        os.fsync(stream.fileno())


def ignore_block(plan, plan_hash):
    # Escape Git wildcards; paths are anchored at the repository root.
    def escaped(value):
        return "".join("\\" + c if c in "\\*?[] #!" else c for c in value)
    return ("\n# local evidence archive " + plan_hash + "\n" +
            "\n".join("/" + escaped(x["path"]) for x in plan["units"]) + "\n").encode()


def apply(plan_path):
    plan_path = Path(plan_path)
    plan = load(plan_path)
    verify_pins(plan)
    repo, archive = Path(plan["repo"]), Path(plan["archive"])
    if archive.exists() or archive.is_symlink():
        fail("destination exists; no retry or automatic resume")
    no_symlink_ancestors(archive, Path(archive.anchor))
    for unit in plan["units"]:
        no_symlink_ancestors(repo / unit["path"], repo)
        check_tree(repo / unit["path"], unit["snapshot"])
    verify_pins(plan)
    archive.mkdir()
    mkdirs(archive / "metadata")
    mkdirs(archive / "data")
    fsync_dir(archive.parent)
    write_new(archive / "metadata/plan.json", plan_path.read_bytes())
    write_new(archive / "metadata/selection.json", Path(plan["selection"]).read_bytes())
    write_new(archive / "metadata/archive_evidence.py", Path(__file__).read_bytes())
    put_json(archive / "metadata/apply-started.json", {"plan_sha256": digest(plan_path), "pid": os.getpid()})
    exclude = git_path(repo, "info/exclude")
    if exclude.is_symlink():
        fail("refuse symlink local exclusion file")
    old = exclude.read_bytes() if exclude.exists() else b""
    old_mode = stat.S_IMODE(exclude.stat().st_mode) if exclude.exists() else None
    new = old + ignore_block(plan, digest(plan_path))
    write_new(archive / "metadata/info-exclude.before", old)
    put_json(archive / "metadata/info-exclude.json", {"path": str(exclude), "existed": exclude.exists(),
             "mode": old_mode, "before_sha256": sha_bytes(old), "after_sha256": sha_bytes(new)})
    journal(archive, "local-exclude-intent")
    mkdirs(exclude.parent)
    with exclude.open("wb") as stream:
        stream.write(new)
        stream.flush()
        os.fsync(stream.fileno())
    fsync_dir(exclude.parent)
    journal(archive, "local-exclude-written")
    for unit in plan["units"]:
        rel = unit["path"]
        source, target = repo / rel, archive / "data" / rel
        verify_pins(plan)
        check_tree(source, unit["snapshot"])
        mkdirs(target.parent)
        journal(archive, "rename-intent", path=rel)
        os.rename(source, target)
        fsync_dir(source.parent)
        fsync_dir(target.parent)
        journal(archive, "renamed", path=rel)
        os.symlink(str(target), source, target_is_directory=unit["snapshot"]["kind"] == "directory")
        fsync_dir(source.parent)
        journal(archive, "linked", path=rel)
    checks = verify(plan_path, require_receipt=False)
    put_json(archive / "metadata/archive-index.json", {
        "plan_sha256": digest(plan_path), "file_hashes": "plan.json#/units/*/snapshot/files",
        "counts": plan["counts"], "units": [
            {"old_path": str(repo / x["path"]), "archive_path": str(archive / "data" / x["path"]),
             "kind": x["kind"], "files": len(x["snapshot"]["files"]),
             "bytes": sum(y["bytes"] for y in x["snapshot"]["files"].values()),
             "before_snapshot_sha256": sha_bytes(json_bytes(x["snapshot"])),
             "after_snapshot_sha256": sha_bytes(json_bytes(snapshot(archive / "data" / x["path"])))}
            for x in plan["units"]]})
    paths0 = b"".join(os.fsencode(x) + b"\0" for x in plan["tracked_selected"])
    write_new(archive / "metadata/git-rm-cached.paths0", paths0)
    history = [x["path"] + ("/" if x["snapshot"]["kind"] == "directory" else "") for x in plan["units"]]
    write_new(archive / "metadata/history-exclusion.paths", ("\n".join(history) + "\n").encode())
    put_json(archive / "metadata/git-actions-not-executed.json", {
        "git_rm_cached_argv": ["git", "-C", str(repo), "--literal-pathspecs", "rm", "--cached",
            "--pathspec-from-file=" + str(archive / "metadata/git-rm-cached.paths0"), "--pathspec-file-nul"],
        "history_exclusion_paths": history, "executed": False,
        "warning": "History rewrite belongs to the user; no index/history mutation was performed."})
    put_json(archive / "metadata/applied.json", checks)
    journal(archive, "complete", receipt_sha256=digest(archive / "metadata/applied.json"))
    fsync_dir(archive / "metadata")
    return checks


def verify(plan_path, require_receipt=True):
    plan = load(plan_path)
    verify_pins(plan)
    repo, archive = Path(plan["repo"]), Path(plan["archive"])
    if digest(archive / "metadata/plan.json") != digest(plan_path):
        fail("archived plan mismatch")
    if require_receipt and not (archive / "metadata/applied.json").is_file():
        fail("no completed apply receipt")
    logical_count = 0
    for unit in plan["units"]:
        source, target = repo / unit["path"], archive / "data" / unit["path"]
        if not source.is_symlink() or os.readlink(source) != str(target):
            fail("replacement link mismatch: " + str(source))
        check_tree(target, unit["snapshot"])
        for name, info in unit["snapshot"]["files"].items():
            logical = source if name == "" else source / name
            if digest(logical) != info["sha256"]:
                fail("old logical path changed: " + str(logical))
            logical_count += 1
        ignored = subprocess.run(["git", "-C", str(repo), "check-ignore", "--no-index", "--quiet", "--", unit["path"]])
        if ignored.returncode != 0:
            fail("replacement is not locally ignored: " + unit["path"])
    verify_pins(plan)
    return {"plan_sha256": digest(plan_path), "counts": plan["counts"], "old_logical_files_verified": logical_count,
            "physical_snapshots_equal": True, "git_index_unchanged": True,
            "all_links_locally_ignored": True, "reviewed": False, "accepted": False, "certified": False}


def rollback(plan_path):
    plan = load(plan_path)
    verify_pins(plan)
    repo, archive = Path(plan["repo"]), Path(plan["archive"])
    if (archive / "metadata/rolled-back.json").exists():
        fail("rollback already completed")
    # Validate all units before the first reversal, including interrupted moves.
    moved = []
    for unit in plan["units"]:
        source, target = repo / unit["path"], archive / "data" / unit["path"]
        if target.exists():
            check_tree(target, unit["snapshot"])
            if source.is_symlink():
                if os.readlink(source) != str(target):
                    fail("unexpected link; manual intervention required")
            elif source.exists():
                fail("unexpected original path; will not overwrite")
            moved.append(unit)
        else:
            no_symlink_ancestors(source, repo)
            check_tree(source, unit["snapshot"])
    info_path = archive / "metadata/info-exclude.json"
    info = load(info_path) if info_path.exists() else None
    if info:
        exclusion = Path(info["path"])
        current_hash = digest(exclusion) if exclusion.exists() else sha_bytes(b"")
        if exclusion.is_symlink() or current_hash not in (info["before_sha256"], info["after_sha256"]):
            fail("local exclusion file changed; preserve and merge manually")
    for unit in reversed(moved):
        source, target = repo / unit["path"], archive / "data" / unit["path"]
        journal(archive, "rollback-intent", path=unit["path"])
        if source.is_symlink():
            source.unlink()
        os.rename(target, source)
        fsync_dir(source.parent)
        fsync_dir(target.parent)
        journal(archive, "restored", path=unit["path"])
    if info:
        if info["existed"]:
            with exclusion.open("wb") as stream:
                stream.write((archive / "metadata/info-exclude.before").read_bytes())
                stream.flush()
                os.fsync(stream.fileno())
            os.chmod(exclusion, info["mode"])
        else:
            if exclusion.exists():
                exclusion.unlink()
        fsync_dir(exclusion.parent)
    for unit in plan["units"]:
        check_tree(repo / unit["path"], unit["snapshot"])
    verify_pins(plan)
    value = {"plan_sha256": digest(plan_path), "restored_units": len(moved), "index_unchanged": True}
    put_json(archive / "metadata/rolled-back.json", value)
    journal(archive, "rollback-complete")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("plan")
    for name in ("repo", "archive", "selection", "out"):
        p.add_argument("--" + name, required=True)
    for name in ("apply", "verify", "rollback"):
        sub.add_parser(name).add_argument("--plan", required=True)
    args = parser.parse_args()
    if args.command == "plan":
        value = make_plan(args.repo, args.archive, args.selection, args.out)
    else:
        value = globals()[args.command](args.plan)
    print(json.dumps(value, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as error:
        print("STOP: " + str(error), file=sys.stderr)
        sys.exit(1)
