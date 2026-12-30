"""No analyzer processes: checks for path/argv isolation only."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('output_paths', Path(__file__).with_name('output_paths.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class OutputPathsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.out = self.base/'run'
        self.out.mkdir()
        self.specs = self.base/'specs'
        self.specs.mkdir()

    def rewrite(self, args):
        return m.rewrite(args, self.out, self.specs)

    def test_split_and_equal_every_known_output(self):
        for flag in sorted(m.PATH_OPTIONS):
            with self.subTest(flag=flag):
                path = str(self.out/'sub/name')
                self.assertEqual(self.rewrite([flag, 'sub/name']), [flag, path])
                self.assertEqual(self.rewrite([flag+'=sub/name']), [flag+'='+path])

    def test_absolute_fresh_child_is_allowed(self):
        path = str(self.out/'fresh.json')
        self.assertEqual(self.rewrite(['-report-csv', path]), ['-report-csv', path])

    def test_escapes_and_specs_rejected_both_forms(self):
        for path in ('../escape', str(self.base/'outside'), str(self.specs/'log'), str(self.out)):
            for args in (['-wp-report-json', path], ['-wp-report-json='+path]):
                with self.subTest(args=args), self.assertRaises(ValueError):
                    self.rewrite(args)

    def test_existing_file_directory_and_basename_rejected(self):
        (self.out/'old').write_text('history')
        (self.out/'session').mkdir()
        (self.out/'report.csv').write_text('history')
        for args in (['-ocode', 'old'], ['-wp-session=session'], ['-wp-report-basename=report']):
            with self.subTest(args=args), self.assertRaises(ValueError):
                self.rewrite(args)
        self.assertEqual((self.out/'old').read_text(), 'history')

    def test_symlink_escape_and_dangling_target_rejected(self):
        (self.out/'escape').symlink_to(self.specs, target_is_directory=True)
        (self.out/'dangling').symlink_to(self.out/'not-created')
        for path in ('escape/log', 'dangling'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.rewrite(['-ocode', path])

    def test_missing_and_empty_values_rejected(self):
        for args in (['-ocode'], ['-ocode='], ['-ocode','-wp']):
            with self.subTest(args=args), self.assertRaises(ValueError):
                self.rewrite(args)

    def test_frontend_outputs_and_state_forbidden(self):
        for flag in m.PATH_OPTIONS | m.FORBIDDEN | m.FRONTEND_FORBIDDEN | {'-eva-log','-custom-session'}:
            for args in ([flag, 'x'], [flag+'=x']):
                with self.subTest(args=args), self.assertRaises(ValueError):
                    m.validate(args, self.out, self.specs)

    def test_state_and_indirect_args_forbidden_in_analysis(self):
        for flag in m.FORBIDDEN:
            for args in ([flag, 'x'], [flag+'=x']):
                with self.subTest(args=args), self.assertRaises(ValueError):
                    self.rewrite(args)

    def test_log_map_paths_and_categories(self):
        result = self.rewrite(['-kernel-log=a:kernel.log,iruw:errors.log', '-wp-log', ':wp.log'])
        self.assertEqual(result, ['-kernel-log=a:'+str(self.out/'kernel.log')+',iruw:'+str(self.out/'errors.log'), '-wp-log', ':'+str(self.out/'wp.log')])
        for value in ('a:../escape', 'a:good,i:'+str(self.specs/'bad'), 'no-colon', 'unknown:log', 'a:'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.rewrite(['-eva-log='+value])

    def test_nonoutput_inputs_and_modes_unchanged(self):
        args = ['-wp', '-wp-cache', 'none', '-wp-report', '/templates/report', '-wp-why3-config=/config/why3', '-wp-prover', 'qed', '-then', '-eva']
        self.assertEqual(self.rewrite(args), args)
        self.assertEqual(m.validate(['-machdep=x86_64', '-cpp-extra-args=-I /headers'], self.out, self.specs), ['-machdep=x86_64', '-cpp-extra-args=-I /headers'])

    def test_runroot_in_specs_rejected(self):
        with self.assertRaises(ValueError):
            m.rewrite([], self.specs/'run', self.specs)

    def test_future_runner_files_and_views_reserved(self):
        for path in sorted(m.RESERVED) + ['resolved/contracts.acsl', 'source-view/CycloneTCP/api.c']:
            for flag in ('-ocode', '-wp-report-json'):
                with self.subTest(path=path, flag=flag), self.assertRaises(ValueError):
                    self.rewrite([flag, path])

    def test_pure_no_mutation_or_directory_creation(self):
        args=['-report-csv=deep/results.csv'];before=list(args)
        m.validate(args, self.out, self.specs, frontend=False)
        self.assertEqual(args,before)
        self.assertFalse((self.out/'deep').exists())


if __name__ == '__main__':
    unittest.main()
