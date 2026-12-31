"""Capture current tracked inputs and required working-tree source into a private tree."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json
import os
import subprocess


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
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--tools", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--target-source", action="append", required=True)
    args = parser.parse_args()
    assert all(not Path(name).is_absolute() and ".." not in Path(name).parts for name in args.target_source)
    assert not args.out.exists()
    args.out.mkdir(parents=True)
    files, commands = {}, []
    repos = ["CycloneTCP", "Common", "CycloneCRYPTO", "CycloneSSL"]
    for repo in repos:
        root = args.source / repo
        argv = ["git", "-C", str(root), "ls-files", "-z"]
        result = subprocess.run(argv, capture_output=True, check=True)
        commands.append({"argv": argv, "returncode": result.returncode,
                         "stdout_sha256": hashlib.sha256(result.stdout).hexdigest()})
        names = {name for name in result.stdout.decode().split("\0") if name}
        # Include newly added production C/H without copying other workers' active packages.
        for directory, dirs, names_here in os.walk(root):
            dirs[:] = [n for n in dirs if n not in (".git", "proof", "fixes", "__pycache__") and not n.startswith("out")]
            names.update(str((Path(directory) / n).relative_to(root))
                         for n in names_here if Path(n).suffix in (".c", ".h"))
        for name in names:
            path = root / name
            if path.is_file():
                files[str(path.absolute())] = str(Path(repo) / name)
    payload = args.source / "CycloneTCP/proof/frama-c/specs/runners/payloads/approved_baseline.py"
    spec = importlib.util.spec_from_file_location("snapshot_approved", payload)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for name in module.INPUTS:
        path = args.source / "CycloneTCP" / name
        assert path.is_file(), path
        files[str(path.absolute())] = str(Path("CycloneTCP") / name)
    # Include the actually updated importer/runtime and existing local caches,
    # even when those tool files have not yet been added to the Git index.
    for sub in ['proof/frama-c/specs/tools', 'proof/frama-c/specs/contracts/CycloneTCP',
                'proof/frama-c/specs/contracts/Common']:
        directory = args.source / 'CycloneTCP' / sub
        if directory.is_dir():
            for path in directory.rglob('*'):
                if path.is_file():
                    files[str(path.absolute())] = str(Path('CycloneTCP') / path.relative_to(args.source / 'CycloneTCP'))
    catalog = args.source / 'CycloneTCP/proof/frama-c/specs/contracts/catalog.json'
    assert catalog.is_file()
    files[str(catalog.absolute())] = 'CycloneTCP/proof/frama-c/specs/contracts/catalog.json'
    before = {name: sha(name) for name in sorted(files)}
    save(args.out / "inputs-before.json", before)
    for name, relative in files.items():
        path = args.out / "project" / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(Path(name).read_bytes())
        assert sha(path) == before[name]
    after = {name: sha(name) for name in sorted(files)}
    save(args.out / "inputs-after.json", after)
    assert before == after, "Source changed during copy; preserve the failed attempt"
    for repo in repos:
        target = args.out / "project" / repo
        (target / ".git").symlink_to((args.source / repo / ".git").resolve(), target_is_directory=True)
        for argv in (["git", "rev-parse", "--show-toplevel"], ["git", "rev-parse", "HEAD"]):
            result = subprocess.run(argv, cwd=target, capture_output=True, text=True, check=True)
            commands.append({"argv": argv, "cwd": str(target), "returncode": result.returncode,
                             "stdout": result.stdout, "stderr": result.stderr})
            if argv[-1] == "--show-toplevel":
                assert Path(result.stdout.strip()) == target
    (args.out / "project/.proof-tools").symlink_to(args.tools.resolve(), target_is_directory=True)
    target = args.out / "project/CycloneTCP"
    result = subprocess.run(["git", "cat-file", "-t", module.BASE], cwd=target,
                            capture_output=True, text=True, check=True)
    assert result.stdout.strip() == "commit"
    save(args.out / "git-read-only-binding.json", commands)
    save(args.out / "READY.json", {"project_root": str(target), "copied_files": len(files),
         "inputs_before_sha256": sha(args.out / "inputs-before.json"),
         "inputs_after_sha256": sha(args.out / "inputs-after.json"), "stable": True,
         "target_sources": {name: sha(target / name) for name in args.target_source},
         "path_scope": "Each original tracked pathname is retained, including byte-copied compatibility symlink aliases; no resolve-based path deduplication.",
         "baseline_base_commit": module.BASE,
         "scope": "Actual working-tree source hashes, not a clean-tree claim. Read-only Git links supply baseline objects; no writes to Git. No saved analysis state reused.",
         "reviewed": False, "accepted": False, "certified": False})
    print(json.dumps({"root": str(target), "files": len(files), "stable": True}))


if __name__ == "__main__":
    main()
