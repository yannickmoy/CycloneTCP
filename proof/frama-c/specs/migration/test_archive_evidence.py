#!/usr/bin/env python3
"""Temporary-repository tests; never stage or modify the real repository index."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest import mock

SPEC = importlib.util.spec_from_file_location("archive_evidence", Path(__file__).with_name("archive_evidence.py"))
A = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(A)


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        self.bundle = "proof/frama-c/codebase/parallel-example"
        self.file(self.bundle + "/contract.c", b"/* source kept inside intact historical bundle */\n")
        self.file(self.bundle + "/raw/report.json", b'{"valid":false}\n')
        self.file(self.bundle + "/empty/.keep", b"")
        (self.repo / self.bundle / "actual-empty").mkdir()
        self.file("proof/frama-c/specs/migration/MIGRATION_STATUS.json", json.dumps({
            "bundles": [{"path": self.bundle, "classification": "unreviewed_lazy_at_review"}]}).encode())
        subprocess.run(["git", "-C", str(self.repo), "add", "--", "."], check=True)
        self.file(self.bundle + "/untracked.log", b"untracked companion\n")
        self.archive = self.root / "archive"
        self.selection = self.root / "selection.json"
        self.plan = self.root / "plan.json"
        self.units = [{"path": self.bundle, "kind": "bundle", "reason": "intact unreviewed archive"}]

    def file(self, rel, data):
        p = self.repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        return p

    def prepare(self):
        self.selection.write_text(json.dumps({"units": self.units}))
        return A.make_plan(self.repo, self.archive, self.selection, self.plan)

    def test_roundtrip_preserves_bytes_modes_index_and_untracked(self):
        p = self.repo / self.bundle / "contract.c"
        p.chmod(0o640)
        before = A.snapshot(self.repo / self.bundle)
        idx = A.index_identity(self.repo)
        counts = self.prepare()
        self.assertEqual((counts["files"], counts["tracked_files"]), (4, 3))
        receipt = A.apply(self.plan)
        self.assertEqual(receipt["old_logical_files_verified"], 4)
        self.assertTrue((self.repo / self.bundle).is_symlink())
        self.assertEqual(A.index_identity(self.repo), idx)
        self.assertEqual(A.digest(p), before["files"]["contract.c"]["sha256"])
        self.assertTrue((self.repo / self.bundle / "actual-empty").is_dir())
        self.assertEqual(A.verify(self.plan), receipt)
        selected = (self.archive / "metadata/git-rm-cached.paths0").read_bytes().split(b"\0")
        self.assertNotIn((self.bundle + "/untracked.log").encode(), selected)
        self.assertEqual(A.load(self.archive / "metadata/git-actions-not-executed.json")["executed"], False)
        A.rollback(self.plan)
        self.assertFalse((self.repo / self.bundle).is_symlink())
        self.assertEqual(A.snapshot(self.repo / self.bundle), before)
        self.assertEqual(A.index_identity(self.repo), idx)

    def test_source_change_after_plan_rejected_without_archive(self):
        self.prepare()
        (self.repo / self.bundle / "contract.c").write_bytes(b"new")
        with self.assertRaises(ValueError):
            A.apply(self.plan)
        self.assertFalse(self.archive.exists())

    def test_index_change_after_plan_rejected(self):
        self.prepare()
        self.file("new.txt", b"new")
        subprocess.run(["git", "-C", str(self.repo), "add", "new.txt"], check=True)
        with self.assertRaises(ValueError):
            A.apply(self.plan)
        self.assertFalse(self.archive.exists())

    def test_occupied_archive_rejected(self):
        self.prepare()
        self.archive.mkdir()
        with self.assertRaises(ValueError):
            A.apply(self.plan)

    def test_internal_symlink_rejected(self):
        (self.repo / self.bundle / "link").symlink_to("contract.c")
        with self.assertRaises(ValueError):
            self.prepare()

    def test_overlap_rejected(self):
        self.units.append(dict(self.units[0]))
        with self.assertRaises(ValueError):
            self.prepare()

    def test_protected_out_and_specs_paths(self):
        for path in ["out-test/log.json", "proof/frama-c/codebase/out-live/report.json", "proof/frama-c/specs/runner.py"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                A.safe_rel(path)

    def test_current_metadata_and_source_not_report(self):
        for name in ["eva-first-investigation-queue.json", "inventory.json", "runner.py", "net_config.h"]:
            path = "proof/frama-c/codebase/" + name
            self.file(path, b"x" * 1048576)
            subprocess.run(["git", "-C", str(self.repo), "add", "--", path], check=True)
            self.units = [{"path": path, "kind": "report"}]
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.prepare()

    def test_bulky_report_allowed_but_untracked_rejected(self):
        path = "proof/frama-c/codebase/sample-results.json"
        self.file(path, b"x" * 1048576)
        self.units = [{"path": path, "kind": "report"}]
        with self.assertRaises(ValueError):
            self.prepare()
        subprocess.run(["git", "-C", str(self.repo), "add", "--", path], check=True)
        self.assertEqual(self.prepare()["bytes"], 1048576)

    def test_seal_checked_and_mixed_tool_rejected(self):
        base = "proof/frama-c/codebase/sealed"
        p = self.file(base + "/capture/proof.log", b"log\n")
        self.file(base + "/completed.json", json.dumps({"files": {"capture/proof.log": A.digest(p)}}).encode())
        subprocess.run(["git", "-C", str(self.repo), "add", "--", base], check=True)
        self.units = [{"path": base + "/capture", "kind": "sealed_evidence", "seal": base + "/completed.json"}]
        self.assertEqual(self.prepare()["files"], 1)
        self.plan.unlink()
        p.write_bytes(b"changed")
        with self.assertRaises(ValueError):
            self.prepare()
        self.file(base + "/capture/run.py", b"print('hi')")
        with self.assertRaises(ValueError):
            self.prepare()

    def test_interrupted_rename_before_link_can_rollback(self):
        self.prepare()
        before = A.snapshot(self.repo / self.bundle)
        with mock.patch.object(A.os, "symlink", side_effect=OSError("injected link failure")):
            with self.assertRaises(OSError):
                A.apply(self.plan)
        self.assertFalse((self.repo / self.bundle).exists())
        self.assertTrue((self.archive / "data" / self.bundle).exists())
        A.rollback(self.plan)
        self.assertEqual(A.snapshot(self.repo / self.bundle), before)

    def test_rollback_does_not_overwrite_unexpected_path(self):
        self.prepare()
        A.apply(self.plan)
        source = self.repo / self.bundle
        source.unlink()
        source.mkdir()
        (source / "unexpected").write_bytes(b"preserve")
        with self.assertRaises(ValueError):
            A.rollback(self.plan)
        self.assertEqual((source / "unexpected").read_bytes(), b"preserve")

    def test_changed_archive_fails_verification_and_rollback(self):
        self.prepare()
        A.apply(self.plan)
        (self.archive / "data" / self.bundle / "untracked.log").write_bytes(b"modified")
        with self.assertRaises(ValueError):
            A.verify(self.plan)
        with self.assertRaises(ValueError):
            A.rollback(self.plan)

    def test_local_exclude_exactly_restored(self):
        path = A.git_path(self.repo, "info/exclude")
        path.write_bytes(b"# existing local rule\n/local-only\n")
        before = path.read_bytes()
        self.prepare()
        A.apply(self.plan)
        self.assertTrue(path.read_bytes().startswith(before))
        A.rollback(self.plan)
        self.assertEqual(path.read_bytes(), before)

    def test_changed_exclusion_blocks_rollback(self):
        self.prepare()
        A.apply(self.plan)
        path = A.git_path(self.repo, "info/exclude")
        with path.open("ab") as stream:
            stream.write(b"/new-user-rule\n")
        with self.assertRaises(ValueError):
            A.rollback(self.plan)
        self.assertTrue((self.repo / self.bundle).is_symlink())

    def test_duplicate_apply_and_plan_outputs_rejected(self):
        self.prepare()
        with self.assertRaises(FileExistsError):
            self.prepare()
        A.apply(self.plan)
        with self.assertRaises(ValueError):
            A.apply(self.plan)

    def test_malformed_paths_rejected(self):
        for path in ["/absolute", "../outside", "a/../b", "a//b", "a\nb", ""]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                A.safe_rel(path)

    def test_nested_output_requires_exact_bundle_exception(self):
        path = self.bundle + "/out-baseline"
        self.file(path + "/report.json", b"{}")
        with self.assertRaises(ValueError):
            self.prepare()
        self.selection.write_text(json.dumps({"units": self.units, "permitted_nested_out_dirs": [path]}))
        self.assertEqual(A.make_plan(self.repo, self.archive, self.selection, self.plan)["files"], 5)

    def test_protected_top_level_out_without_dash(self):
        for path in ["proof/frama-c/out/report.json", "proof/frama-c/codebase/out2/report.json"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                A.safe_rel(path)


if __name__ == "__main__":
    unittest.main()
