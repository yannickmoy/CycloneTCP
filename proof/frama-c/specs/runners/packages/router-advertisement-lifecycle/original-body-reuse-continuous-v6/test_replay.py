"""Synthetic argument/identity guard tests, never Frama-C proof evidence."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

import replay

spec = importlib.util.spec_from_file_location('test_outputs', replay.ADAPTER / 'upstream/output_paths.py')
outputs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(outputs)


class ReuseGuards(unittest.TestCase):
    def checked(self, args, captured=None):
        with tempfile.TemporaryDirectory() as t:
            return replay.checked_analysis(args, {'target', 'entry'}, Path(t) / 'new',
                                           captured or {}, outputs)

    def test_analysis_profile_mutations_rejected(self):
        for args in [['-cpp-extra-args', '-DMODE=1'], ['-machdep', 'x86_32'],
                     ['-load', 'old.sav'], ['-inline-calls', 'helper'],
                     ['-acsl-import', 'other.acsl'], ['extra.c'],
                     ['-wp-model', 'Bytes'], ['-wp-par', '2'],
                     ['-wp-timeout', '5'], ['-wp-prover', 'unknown']]:
            with self.subTest(args=args), self.assertRaises(AssertionError):
                self.checked(args)

    def test_selectors_must_be_actual_definitions(self):
        self.checked(['-main', 'entry'])
        self.checked(['-rte-initialized', 'entry,target'])
        for arg in ['missing', '*', '@requires', 'target,missing']:
            with self.subTest(arg=arg), self.assertRaises(AssertionError):
                self.checked(['-wp-fct', arg])

    def test_wp_requires_fixed_limits_and_model(self):
        args = ['-wp', '-wp-model', 'Typed', '-wp-par', '1',
                '-wp-timeout', '1', '-wp-cache', 'none']
        self.checked(args)
        for flag in ['-wp-model', '-wp-par', '-wp-timeout', '-wp-cache']:
            cut = args.index(flag)
            with self.subTest(flag=flag), self.assertRaises(AssertionError):
                self.checked(args[:cut] + args[cut + 2:])

    def test_only_named_false_control_selection(self):
        self.checked(['-wp-prop', 'false_control'])
        for value in ['@ensures', '-false_control', 'ensures,requires']:
            with self.subTest(value=value), self.assertRaises(AssertionError):
                self.checked(['-wp-prop', value])

    def test_output_paths_confined(self):
        args, _ = self.checked(['-report-csv', 'properties.csv'])
        self.assertTrue(args[1].endswith('/new/properties.csv'))
        for value in ['/tmp/elsewhere.csv', '../outside.csv', 'analysis.log']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.checked(['-report-csv', value])

    def test_default_state_log_filter_is_explicit(self):
        args, _ = self.checked(['-eva-msg-key', '-initial-state'])
        self.assertEqual(args, ['-eva-msg-key=-initial-state'])
        following, _ = self.checked(['-eva-msg-key', '-initial-state', '-print'])
        self.assertEqual(following, ['-eva-msg-key=-initial-state', '-print'])
        for value in ['-final-states', '-alarm', '-all']:
            with self.subTest(value=value), self.assertRaises(AssertionError):
                self.checked(['-eva-msg-key', value])

    def test_config_must_be_in_current_capture(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / 'why3.conf'
            p.write_text('[main]\n')
            with self.assertRaises(AssertionError):
                self.checked(['-wp-why3-config', str(p)])
            _, inputs = self.checked(['-wp-why3-config', str(p)], {str(p): replay.sha(p)})
            self.assertEqual(inputs, {str(p): replay.sha(p)})

    def test_actual_definition_names(self):
        text = 'void target(int x) {\n}\nstatic char *entry(void) {\n}\nvoid declaration(void);\n'
        self.assertEqual(replay.definition_names(text), {'target', 'entry'})

    def test_original_view_symlinks_require_pinned_real_target(self):
        with tempfile.TemporaryDirectory() as t:
            setup = Path(t) / 'setup'
            view = setup / 'source-view/CycloneTCP'
            view.mkdir(parents=True)
            original = Path(t) / 'original.c'
            original.write_text('void target(void) {}\n')
            link = view / 'original.c'
            link.symlink_to(original)
            pins = {str(original): replay.sha(original)}
            self.assertEqual(replay.checked_original_sources([str(link)], setup, pins), [link])
            with self.assertRaises(AssertionError):
                replay.checked_original_sources([str(original)], setup, pins)
            with self.assertRaises(AssertionError):
                replay.checked_original_sources([str(link)], setup, {})
            original.write_text('void target(void) { int changed; }\n')
            with self.assertRaises(AssertionError):
                replay.checked_original_sources([str(link)], setup, pins)

    def test_actual_two_input_manifest_schemas(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / 'source.c'
            p.write_text('void target(void) {}\n')
            digest = replay.sha(p)
            self.assertEqual(replay.manifest_digest(p, digest, 'inputs'), digest)
            row = {'sha256': digest, 'resolved_path': str(p.resolve())}
            self.assertEqual(replay.manifest_digest(p, row, 'analysis-inputs'), digest)
            for broken in [digest, dict(row, extra='unknown'),
                           dict(row, resolved_path='/different/source.c')]:
                with self.subTest(broken=broken), self.assertRaises(AssertionError):
                    replay.manifest_digest(p, broken, 'analysis-inputs')

    def test_actual_rte_eva_from_stage_flags(self):
        args = ['-main', 'entry', '-no-lib-entry', '-warn-invalid-pointer',
                '-rte', '-rte-select', 'target,entry', '-rte-initialized', 'target,entry',
                '-then', '-no-rte', '-eva', '-eva-precision', '4',
                '-eva-context-depth', '1', '-eva-context-width', '1',
                '-eva-no-skip-stdlib-specs', '-eva-no-remove-redundant-alarms',
                '-deps', '-show-indirect-deps', '-from-verify-assigns']
        result, _ = self.checked(args)
        self.assertEqual(result, args)
        with self.assertRaises(AssertionError):
            self.checked(['-rte-select', 'missing'])
        with self.assertRaises(AssertionError):
            self.checked(['-indirect-deps'])

    def test_wrong_setup_mode_rejected_before_launch(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t)
            (p / 'run.json').write_text(json.dumps({'mode': 'normalized-C'}))
            with self.assertRaises(AssertionError):
                replay.inspect_setup(p, {})


if __name__ == '__main__':
    unittest.main()
