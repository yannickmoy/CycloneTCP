import sys
import tempfile
from pathlib import Path
from unittest.mock import patch
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import verify

class BaselineTests(unittest.TestCase):
    def test_added_filesystem_configuration_is_pinned(self):
        baseline=verify.approved_baseline
        name='config/fs_port_config.h'
        self.assertEqual(baseline.expected_source(verify.ROOT,name),
                         (verify.ROOT/name).read_text())
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);path=root/name;path.parent.mkdir()
            path.write_bytes((verify.ROOT/name).read_bytes()+b'\n')
            with self.assertRaisesRegex(RuntimeError,'filesystem configuration'):
                baseline.expected_source(root,name)

    def test_corrected_baseline_contains_only_pinned_patch(self):
        s=verify.approved_baseline.expected_source(verify.ROOT,'core/bsd_socket_options.c')
        self.assertIn('optval->tv_sec > (INT32_MAX - optval->tv_usec / 1000) / 1000',s)
        self.assertEqual(verify.tokens(s),verify.tokens((verify.ROOT/'core/bsd_socket_options.c').read_text()))

    def test_altered_patch_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); path=root/verify.approved_baseline.PATCH; path.parent.mkdir(parents=True)
            path.write_text('different patch')
            with self.assertRaises(RuntimeError): verify.approved_baseline.expected_source(root,'core/tcp_misc.c')

    def test_prefix_baseline_contains_only_pinned_fix(self):
        name='ipv4/ipv4_misc.c'
        s=verify.approved_baseline.expected_source(verify.ROOT,name)
        self.assertIn('mask = ((1U << length) - 1U) << (32 - length);',s)
        self.assertEqual(verify.tokens(s),verify.tokens((verify.ROOT/name).read_text()))

    def test_altered_prefix_patch_rejected(self):
        baseline=verify.approved_baseline
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            for name in (baseline.PATCH,baseline.PREFIX_PATCH):
                path=root/name;path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes((verify.ROOT/name).read_bytes())
            with (root/baseline.PREFIX_PATCH).open('ab') as stream:stream.write(b'\n')
            with self.assertRaisesRegex(RuntimeError,'IPv4 prefix patch'):
                baseline.expected_source(root,'ipv4/ipv4_misc.c')

    def test_altered_runtime_patch_rejected(self):
        baseline=verify.approved_baseline
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            for name in (baseline.PATCH,baseline.PREFIX_PATCH,baseline.RUNTIME_PATCH):
                path=root/name;path.parent.mkdir(parents=True,exist_ok=True)
                path.write_bytes((verify.ROOT/name).read_bytes())
            with (root/baseline.RUNTIME_PATCH).open('ab') as stream:stream.write(b'\n')
            with self.assertRaisesRegex(RuntimeError,'runtime patch'):
                baseline.expected_source(root,'mibs/mib_common.c')

    def run_source_check(self, text):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            for name in ['http/http_common.c','http/http_common.h','core/tcp_misc.c']:
                path=root/name; path.parent.mkdir(parents=True,exist_ok=True); path.write_text(text)
            def output(cmd,**kwargs):
                if 'rev-parse' in cmd: return verify.COMMON_BASE
                if 'status' in cmd: return ''
                return 'core/tcp_misc.c'
            with patch.object(verify,'ROOT',root),patch.object(verify,'output',side_effect=output),patch.object(verify.approved_baseline,'expected_source',return_value='int f(void) { return 0; }'):
                verify.check_source(root)

    def test_comments_permitted(self):
        self.run_source_check('/* annotation */ int f(void) { return 0; }')

    def test_unrelated_executable_change_rejected(self):
        with self.assertRaises(RuntimeError): self.run_source_check('int f(void) { return 1; }')

class CommonSnapshotTests(unittest.TestCase):
    def test_dependency_edit_rejected_before_publication(self):
        import hashlib
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); header=root/'header.h'; header.write_text('old')
            expected={'header.h': hashlib.sha256(header.read_bytes()).hexdigest()}
            header.write_text('new')
            with patch.object(verify,'output',return_value='header.h\0'),patch.object(verify,'check_source'):
                with self.assertRaises(RuntimeError): verify.check_common_snapshot(root,expected)

    def test_same_bytes_still_rechecks_pinned_revision(self):
        import hashlib
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); header=root/'header.h'; header.write_text('old')
            expected={'header.h': hashlib.sha256(header.read_bytes()).hexdigest()}
            with patch.object(verify,'output',return_value='header.h\0'),patch.object(verify,'check_source',side_effect=RuntimeError('moved revision')):
                with self.assertRaisesRegex(RuntimeError,'moved revision'):
                    verify.check_common_snapshot(root,expected)
