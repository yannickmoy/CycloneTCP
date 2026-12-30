import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import inventory as m

IDENTITY = "ipv6/ndp_router_adv.c:ndpRouterAdvInit:1"


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.package = self.root / "package"
        self.package.mkdir()
        self.queue = {IDENTITY: {"identity": IDENTITY, "reviewed": False, "stage": "investigate"}}

    def file(self, relative, text):
        p = self.package / relative
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        return p

    def plan(self, **kw):
        return m.inventory(self.package, [IDENTITY], [], self.queue, **kw)

    def test_roles_keep_executable_inputs_separate_from_ast_and_logs(self):
        cases = {"contracts.json": ("specification_candidate", "contracts"),
                 "logic.c.acsl.in": ("specification_candidate", "contracts"),
                 "run.py": ("runner_candidate", "tools"),
                 "out/entry.c": ("fixture_candidate", "tools"),
                 "view/core/net.c": ("materialized_source_candidate", "contracts"),
                 "original/core/net.c": ("captured_original_source", "evidence"),
                 "out/parsed.c": ("raw_or_generated_evidence", "evidence"),
                 "out/command.log": ("raw_or_generated_evidence", "evidence"),
                 "history/runner.py": ("historical_semantic_input", "historical")}
        for path, expected in cases.items():
            with self.subTest(path=path):
                self.assertEqual(m.classify(Path(path)), expected)

    def test_unreviewed_is_lazy_and_acceptance_is_not_inferred(self):
        self.file("runner.py", "pass\n")
        result = self.plan()
        self.assertEqual(result["review"]["class"], "unreviewed_lazy_at_review")
        self.assertFalse(result["action_authorized"])
        self.assertTrue(result["files"][0]["proposed_destination"].startswith("proof/frama-c/specs/runners/"))

    def test_queue_review_and_original_report_flags_remain_distinct(self):
        self.queue[IDENTITY]["reviewed"] = True
        result = m.review_status([IDENTITY], [("worker-result.json", {"reviewed": False, "accepted": False, "certified": False})], self.queue)
        self.assertEqual(result["class"], "all_named_primaries_queue_reviewed")
        self.assertIs(result["reported_flags"][0]["flags"]["accepted"], False)
        self.assertIs(result["reported_flags"][0]["flags"]["reviewed"], False)

    def test_primary_identity_does_not_mine_helpers_or_prose(self):
        ids, unresolved = m.identities({"targets": [IDENTITY], "helpers": ["x.c:other:1"], "analysis": {"function": "ignored"}})
        self.assertEqual(ids, [IDENTITY])
        self.assertEqual(unresolved, [])
        ids, unresolved = m.identities({"targets": ["ndpRouterAdvInit"]})
        self.assertFalse(ids)
        self.assertEqual(unresolved, ["ndpRouterAdvInit"])

    def test_string_boolean_not_promoted(self):
        result = m.review_status([IDENTITY], [("bad", {"reviewed": "true"})], self.queue)
        self.assertEqual(result["reported_flags"][0]["invalid_flag_types"], ["reviewed"])
        self.assertEqual(result["class"], "unreviewed_lazy_at_review")

    def test_active_package_is_not_content_read_or_hashed(self):
        self.file("freeze.json", "malformed growing metadata")
        self.file("completed.json", "malformed growing metadata")
        self.file("runner.py", "changing\n")
        with mock.patch.object(m, "metadata", side_effect=AssertionError("must not read active metadata")), mock.patch.object(m, "digest", side_effect=AssertionError("must not hash active files")):
            result = self.plan(excluded_roots={self.package})
        self.assertEqual(result["excluded_files"], 3)
        self.assertTrue(all(x["observed_sha256"] is None and x["proposed_destination"] is None for x in result["files"]))

    def test_incomplete_capture_is_blocked_and_preserved(self):
        self.file("failed/inputs-before.json", "{}")
        self.file("failed/entry.c", "int main(void){return 0;}\n")
        result = self.plan(hash_mode="all")
        self.assertEqual(result["excluded_files"], 2)
        self.assertTrue(all("incomplete_or_changed_capture" in x["exclusions"] for x in result["files"]))

    def test_symlink_is_not_followed(self):
        secret = self.root / "outside.py"
        secret.write_text("outside bytes")
        (self.package / "link.py").symlink_to(secret)
        result = self.plan(hash_mode="all")
        row = result["files"][0]
        self.assertEqual(row["role"], "symlink_requires_review")
        self.assertIsNone(row["observed_sha256"])
        self.assertIsNone(row["proposed_destination"])

    def test_seal_hash_mismatch_blocks_proposal_without_rebasing_external_entries(self):
        source = self.file("runner.py", "pass\n")
        self.file("completed.json", json.dumps({"files": {"runner.py": "a" * 64, "/historical/runner.py": "b" * 64}}))
        result = self.plan()
        row = next(x for x in result["files"] if x["path"] == str(source))
        self.assertFalse(row["declared_hash_match"])
        self.assertIsNone(row["proposed_destination"])
        self.assertEqual(result["seal_references"][0]["external_entries_not_rebased"], 1)

    def test_relative_paths_preserved_and_duplicate_content_only_reported(self):
        self.file("one/entry.c", "same")
        self.file("two/entry.c", "same")
        result = self.plan()
        destinations = [x["proposed_destination"] for x in result["files"]]
        self.assertEqual(len(set(destinations)), 2)
        self.assertEqual(len(result["duplicate_observed_content"]), 1)
        self.assertEqual(len(list(self.package.rglob("entry.c"))), 2)

    def test_evidence_sources_hash_mode_is_explicit(self):
        self.file("command.log", "raw")
        result = self.plan()
        self.assertIsNone(result["files"][0]["observed_sha256"])
        self.assertIsNotNone(self.plan(hash_mode="all")["files"][0]["observed_sha256"])

    def test_output_inside_inputs_or_existing_output_rejected(self):
        with self.assertRaises(ValueError):
            m.write_new(self.package / "out.json", {}, [self.package])
        link = self.root / "alias"
        link.symlink_to(self.package, target_is_directory=True)
        with self.assertRaises(ValueError):
            m.write_new(link / "out.json", {}, [self.package])
        out = self.root / "out.json"
        m.write_new(out, {"old": True}, [self.package])
        with self.assertRaises(FileExistsError):
            m.write_new(out, {"new": True}, [self.package])
        self.assertEqual(json.loads(out.read_text()), {"old": True})

    def test_capture_process_discovers_input_root_and_exact_input_files(self):
        proc = self.root / "proc"
        process = proc / "999999"
        process.mkdir(parents=True)
        process.joinpath("cwd").symlink_to(self.root, target_is_directory=True)
        out = self.root / "capture"
        out.mkdir()
        model = self.root / "model.h"
        model.write_text("model")
        (out / "inputs-before.json").write_text(json.dumps({str(model): m.digest(model)}))
        args = ["python3", str(self.package / "full_share_freeze_outputs.py"), "--out", str(out), "--input-root", str(self.package)]
        (process / "cmdline").write_bytes(b"\0".join(x.encode() for x in args) + b"\0")
        roots, files, observations, warnings = m.activity(proc)
        self.assertIn(self.package, roots)
        self.assertIn(model, files)
        self.assertEqual(len(observations), 1)
        self.assertFalse(warnings)

    def test_discovery_uses_queue_record_links_not_result_filename_guess(self):
        self.queue[IDENTITY]["review_record"] = "strange-review-name.json"
        project = self.root / "project"
        result = m.discover(project, [], self.queue, {"sha256": "test"})
        self.assertEqual(result["review_record_links"][0]["identities"], [IDENTITY])
        self.assertFalse(result["review_record_links"][0]["exists"])

    def test_catalog_is_a_source_candidate(self):
        self.assertEqual(m.classify(Path("catalog.json")), ("specification_candidate", "contracts"))

    def test_oversized_report_retains_hash_and_explicit_identity(self):
        path = self.file("worker-result.json", json.dumps({"targets": [IDENTITY]}))
        with mock.patch.object(m, "METADATA_LIMIT", 1):
            result = m.inventory(self.package, [IDENTITY], [path], self.queue)
        self.assertEqual(result["report_references"][0]["sha256"], m.digest(path))
        self.assertIn("metadata_error", result["report_references"][0])
        self.assertEqual(result["explicit_identity_bindings"], [IDENTITY])
        self.assertEqual(result["review"]["class"], "unreviewed_lazy_at_review")

    def test_discovery_lists_evidence_directories_without_disposal_claim(self):
        project = self.root / "project"
        out = project / "proof/frama-c/codebase/out-test"
        out.mkdir(parents=True)
        result = m.discover(project, [], self.queue, {})
        self.assertEqual(result["evidence_directory_candidates"], [str(out)])
        self.assertIn("no directory is declared disposable", result["evidence_directory_qualification"])

    def test_missing_local_manifest_file_is_reported(self):
        self.file("artifacts.json", json.dumps({"gone.py": "a" * 64}))
        result = self.plan()
        self.assertEqual(result["missing_declared_paths"][0]["path"], str(self.package / "gone.py"))
        self.assertEqual(result["missing_declared_paths"][0]["declared_hashes"][0]["sha256"], "a" * 64)

    def test_metadata_size_limit_is_a_reported_blocker(self):
        path = self.file("report.json", "{}")
        with mock.patch.object(m, "METADATA_LIMIT", 1):
            with self.assertRaises(ValueError):
                m.metadata(path)


if __name__ == "__main__":
    unittest.main()
