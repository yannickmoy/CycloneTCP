import sys
import tempfile
from pathlib import Path
from unittest.mock import patch
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import verify

class BaselineTests(unittest.TestCase):
    def test_authorized_repairs_match_current_executable_sources(self):
        baseline = verify.approved_baseline
        for name in baseline.REPAIR_FILES:
            with self.subTest(source=name):
                self.assertEqual(verify.tokens(baseline.expected_source(verify.ROOT, name)),
                                 verify.tokens((verify.ROOT / name).read_text(errors='surrogateescape')))

    def test_repair_patch_tampering_is_rejected(self):
        baseline = verify.approved_baseline
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for name in baseline.INPUTS:
                source = verify.ROOT / name
                if source.is_file():
                    destination = root / name
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(source.read_bytes())
            with (root / baseline.REPAIR_PATCH).open('ab') as stream:
                stream.write(b'\n')
            with self.assertRaisesRegex(RuntimeError, 'implementation repair patch'):
                baseline.expected_source(root, baseline.REPAIR_FILES[0])

    def test_dependency_references_match_and_reject_tampering(self):
        baseline = verify.approved_baseline
        for name, entry in baseline.DEPENDENCY_SOURCES.items():
            with self.subTest(dependency=name):
                expected = baseline.expected_dependency_source(verify.ROOT, name)
                self.assertEqual(verify.tokens(expected),
                                 verify.tokens((verify.ROOT / name).read_text(errors='surrogateescape')))
                with tempfile.TemporaryDirectory() as temporary:
                    root = Path(temporary)
                    reference = root / entry['reference']
                    reference.parent.mkdir(parents=True)
                    reference.write_text(expected + '\n')
                    with self.assertRaisesRegex(RuntimeError, 'dependency reference differs'):
                        baseline.expected_dependency_source(root, name)

    def test_ndp_annotation_branches_preserve_executable_tokens(self):
        guard = ('#if (NDP_SUPPORT == ENABLED)\n/*@ assigns cache[0 .. 7]; */\n'
                 '#else\n/*@ assigns \\nothing; */\n#endif\n')
        body = 'void clear(void) { f(); }'
        self.assertEqual(verify.tokens(guard + body), verify.tokens(body))

    def test_ndp_annotation_guard_cannot_hide_code(self):
        guard = ('#if (NDP_SUPPORT == ENABLED)\n/*@ assigns cache[0 .. 7]; */\n'
                 '#else\n/*@ assigns \\nothing; */\n#endif\n')
        for marker in ('#else', '#endif'):
            with self.subTest(branch=marker):
                changed = guard.replace(marker, 'void changed(void);\n' + marker)
                self.assertNotEqual(verify.tokens(changed), [])

    def test_ndp_annotation_guard_cannot_hide_string_literals(self):
        text = ('#if (NDP_SUPPORT == ENABLED)\nconst char *s = "/*@";\n'
                '#else\n/*@ assigns \\nothing; */\n#endif\n')
        self.assertIn('s', verify.tokens(text))

    def test_spi_shift_repairs_preserve_the_other_production_tokens(self):
        baseline = verify.approved_baseline
        for name in baseline.SPI_BYTE_SHIFT_FILES:
            with self.subTest(source=name):
                source = baseline.expected_source(verify.ROOT, name)
                self.assertEqual(verify.tokens(source),
                                 verify.tokens((verify.ROOT / name).read_text(errors='surrogateescape')))

    def test_altered_spi_shift_patch_is_rejected(self):
        baseline = verify.approved_baseline
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for name in baseline.INPUTS:
                source = verify.ROOT / name
                if source.is_file():
                    destination = root / name
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(source.read_bytes())
            with (root / baseline.SPI_BYTE_SHIFT_PATCH).open('ab') as stream:
                stream.write(b'\n')
            with self.assertRaisesRegex(RuntimeError, 'SPI-byte shift patch'):
                baseline.expected_source(root, baseline.SPI_BYTE_SHIFT_FILES[0])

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

    def test_random_range_baseline_contains_only_pinned_fix(self):
        name = 'core/net_misc.c'
        source = verify.approved_baseline.expected_source(verify.ROOT, name)
        self.assertIn('if(min == 0 && max == UINT32_MAX)', source)
        self.assertEqual(verify.tokens(source), verify.tokens((verify.ROOT/name).read_text()))

    def test_mac_byte_shift_baseline_contains_only_pinned_casts(self):
        name = 'drivers/mac/mimxrt1020_eth_driver.c'
        source = verify.approved_baseline.expected_source(verify.ROOT, name)
        self.assertIn('((uint32_t) interface->macAddr.b[0] << 24)', source)
        self.assertEqual(verify.tokens(source), verify.tokens((verify.ROOT/name).read_text()))

    def test_altered_mac_byte_shift_patch_rejected(self):
        baseline = verify.approved_baseline
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name in (baseline.PATCH, baseline.PREFIX_PATCH, baseline.RUNTIME_PATCH,
                         baseline.RETURN_TEMPORARY_PATCH, baseline.RAND_RANGE_PATCH,
                         baseline.MAC_BYTE_SHIFT_PATCH):
                path = root/name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((verify.ROOT/name).read_bytes())
            with (root/baseline.MAC_BYTE_SHIFT_PATCH).open('ab') as stream:
                stream.write(b'\n')
            with self.assertRaisesRegex(RuntimeError, 'MAC-byte shift patch'):
                baseline.expected_source(root, 'drivers/mac/mimxrt1020_eth_driver.c')

    def test_mac_word_shift_baseline_contains_only_pinned_casts(self):
        name = 'drivers/mac/stm32f4xx_eth_driver.c'
        source = verify.approved_baseline.expected_source(verify.ROOT, name)
        self.assertIn('((uint32_t) interface->macAddr.w[1] << 16)', source)
        self.assertEqual(verify.tokens(source), verify.tokens((verify.ROOT/name).read_text()))

    def test_altered_mac_word_shift_patch_rejected(self):
        baseline = verify.approved_baseline
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name in (baseline.PATCH, baseline.PREFIX_PATCH, baseline.RUNTIME_PATCH,
                         baseline.RETURN_TEMPORARY_PATCH, baseline.RAND_RANGE_PATCH,
                         baseline.MAC_BYTE_SHIFT_PATCH, baseline.MAC_WORD_SHIFT_PATCH):
                path = root/name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((verify.ROOT/name).read_bytes())
            with (root/baseline.MAC_WORD_SHIFT_PATCH).open('ab') as stream:
                stream.write(b'\n')
            with self.assertRaisesRegex(RuntimeError, 'MAC-word shift patch'):
                baseline.expected_source(root, 'drivers/mac/stm32f4xx_eth_driver.c')

    def test_third_mac_address_baseline_contains_only_pinned_indices(self):
        for driver in ('esp32', 'm467', 'm5531'):
            name = f'drivers/mac/{driver}_eth_driver.c'
            source = verify.approved_baseline.expected_source(verify.ROOT, name)
            self.assertIn('unicastMacAddr[2].w[0] | ((uint32_t) unicastMacAddr[2].w[1] << 16)', source)
            self.assertEqual(verify.tokens(source), verify.tokens((verify.ROOT/name).read_text()))

    def test_altered_third_mac_address_patch_rejected(self):
        baseline = verify.approved_baseline
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name in (baseline.PATCH, baseline.PREFIX_PATCH, baseline.RUNTIME_PATCH,
                         baseline.RETURN_TEMPORARY_PATCH, baseline.RAND_RANGE_PATCH,
                         baseline.MAC_BYTE_SHIFT_PATCH, baseline.MAC_WORD_SHIFT_PATCH,
                         baseline.MAC_THIRD_ADDRESS_PATCH):
                path = root/name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((verify.ROOT/name).read_bytes())
            with (root/baseline.MAC_THIRD_ADDRESS_PATCH).open('ab') as stream:
                stream.write(b'\n')
            with self.assertRaisesRegex(RuntimeError, 'MAC-third-address patch'):
                baseline.expected_source(root, 'drivers/mac/m467_eth_driver.c')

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
            with patch.object(verify,'ROOT',root),patch.object(verify,'output',side_effect=output),patch.object(verify.approved_baseline,'expected_source',return_value='int f(void) { return 0; }'),patch.object(verify.approved_baseline,'DEPENDENCY_SOURCES',{}):
                verify.check_source(root)

    def test_comments_permitted(self):
        self.run_source_check('/* annotation */ int f(void) { return 0; }')

    def test_unrelated_executable_change_rejected(self):
        with self.assertRaises(RuntimeError): self.run_source_check('int f(void) { return 1; }')

class CommonAnnotationTests(unittest.TestCase):
    def check(self, source, worktree='cpu_endian.c', staged=''):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root/'cpu_endian.c').write_text(source)
            def output(cmd, **kwargs):
                if 'rev-parse' in cmd: return verify.COMMON_BASE
                if 'status' in cmd: return ' M cpu_endian.c'
                if 'diff' in cmd:
                    name = staged if '--cached' in cmd else worktree
                    return name + '\0' if name else ''
                if 'show' in cmd: return 'unsigned f(unsigned x) { return x; }'
                raise AssertionError(cmd)
            with patch.object(verify, 'output', side_effect=output):
                verify.check_common_source(root)

    def test_endian_annotations_permitted(self):
        self.check('/*@ assigns \\result \\from x; */\nunsigned f(unsigned x) { return x; }')

    def test_endian_executable_change_rejected(self):
        with self.assertRaisesRegex(RuntimeError, 'Executable tokens changed'):
            self.check('unsigned f(unsigned x) { return x + 1; }')

    def test_other_common_file_rejected(self):
        with self.assertRaisesRegex(RuntimeError, 'outside approved dependencies'):
            self.check('unsigned f(unsigned x) { return x; }', worktree='os_port_none.c')

    def test_staged_other_common_file_rejected(self):
        with self.assertRaisesRegex(RuntimeError, 'outside approved dependencies'):
            self.check('unsigned f(unsigned x) { return x; }', worktree='', staged='os_port_none.c')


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
