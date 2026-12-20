"""Verify GUI argument preservation and isolation from recorded proof outputs."""
from pathlib import Path
import shlex
import unittest
import gui


class GuiArgumentsTests(unittest.TestCase):
    def test_preserves_proof_inputs_and_settings_with_spaces(self):
        args = ['frama-c', '-machdep', 'x86_64',
                '-cpp-extra-args=-I"a path/config" -DFEATURE=1',
                'source file.c', '-inline-calls', 'helper', '-then', '-wp',
                '-wp-rte', '-wp-fct', 'target', '-wp-model', 'Bytes',
                '-wp-why3-config', '/proof run/why3.conf', '-wp-timeout', '5',
                '-wp-strategy', 'CoreShift', '-wp-prover', 'tip,alt-ergo,z3,cvc5',
                '-wp-report-json', '/proof run/report.json',
                '-wp-session', '/proof run/session', '-wp-script', 'dry']
        actual = gui.analysis_arguments(shlex.join(args), Path('/new gui run'))
        expected = args[1:]
        expected[expected.index('-wp-report-json') + 1] = '/new gui run/report.json'
        expected[expected.index('-wp-session') + 1] = '/new gui run/session'
        self.assertEqual(actual, expected)

    def test_redirects_eva_report_and_equals_form(self):
        args = gui.analysis_arguments(
            'frama-c harness.c -eva -main entry -report '
            '-report-csv old.csv -wp-session=old-session', Path('/gui'))
        self.assertEqual(args, ['harness.c', '-eva', '-main', 'entry', '-report',
                                '-report-csv', '/gui/report.csv', '-wp-session=/gui/session'])

    def test_rejects_non_frama_command_and_missing_output(self):
        for command in ('', 'sh script.sh', 'frama-c a.c -wp-report-json',
                        'frama-c a.c -wp-session -wp'):
            with self.subTest(command=command), self.assertRaises(ValueError):
                gui.analysis_arguments(command, Path('/gui'))


if __name__ == '__main__':
    unittest.main()
