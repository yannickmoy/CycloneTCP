"""Exercise the production token gate with real Git path selection."""
import contextlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import verify


class SourceScope(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.git('init', '-q')
        for name in ('http/http_common.c', 'http/http_common.h',
                     'core/demo.c', 'core/fixes/demo.c'):
            self.write(name, 'int value = 1;\n')
        self.git('add', '.')
        self.base = self.git('write-tree').strip()

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.root, text=True)

    def write(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def check(self):
        def expected(root, name):
            return self.git('show', self.base + ':' + name)
        with patch.object(verify, 'ROOT', self.root), \
             patch.object(verify, 'BASE', self.base), \
             patch.object(verify, 'check_common_source'), \
             patch.object(verify.approved_baseline, 'DEPENDENCY_SOURCES', {}), \
             patch.object(verify.approved_baseline, 'expected_source', expected), \
             contextlib.redirect_stdout(io.StringIO()):
            verify.check_source(self.root / 'unused-common')

    def test_fix_snapshots_and_proof_fixtures_are_not_production(self):
        self.write('fixes/new-repair/before.c', 'int historical = 2;\n')
        self.write('proof/frama-c/fixture.c', 'int harness = 3;\n')
        self.write('core/demo.c', '/*@ requires \\true; */ int value = 1;\n')
        self.git('add', '.')
        self.check()

    def test_changed_production_tokens_still_fail(self):
        self.write('core/demo.c', 'int value = 2;\n')
        with self.assertRaisesRegex(RuntimeError, 'Executable tokens changed in core/demo.c'):
            self.check()

    def test_exclusion_does_not_hide_nested_production_directory(self):
        self.write('core/fixes/demo.c', 'int value = 2;\n')
        with self.assertRaisesRegex(RuntimeError, 'Executable tokens changed in core/fixes/demo.c'):
            self.check()

    def test_externalized_annotation_guards_do_not_hide_executable_code(self):
        annotated='#if TRACE_LEVEL < TRACE_LEVEL_DEBUG\n/*@ assigns \\nothing; */\n#endif\nint f(void);'
        external='#if TRACE_LEVEL < TRACE_LEVEL_DEBUG\n#endif\nint f(void);'
        self.assertEqual(verify.tokens(annotated),verify.tokens(external))
        self.assertEqual(verify.tokens(annotated),verify.tokens(external.replace('\n#endif','\n\n\n#endif')))
        changed=external.replace('#endif','int hidden;\n#endif')
        self.assertNotEqual(verify.tokens(annotated),verify.tokens(changed))
        two='#if (NDP_SUPPORT == ENABLED)\n/*@ assigns \\nothing; */\n#else\n/*@ assigns \\nothing; */\n#endif\nint f(void);'
        empty=two.replace('/*@ assigns \\nothing; */\n','')
        self.assertEqual(verify.tokens(two),verify.tokens(empty))
        self.assertNotEqual(verify.tokens(two),verify.tokens(empty.replace('#else','int hidden;\n#else')))


if __name__ == '__main__':
    unittest.main()
