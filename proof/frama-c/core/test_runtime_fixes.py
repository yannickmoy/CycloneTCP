"""Native regression checks for the six authorized implementation fixes."""
from pathlib import Path
import subprocess
import unittest
from inventory import ROOT

class RuntimeFixTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = ROOT / 'proof/frama-c/core/out-runtime-tests'
        cls.out.mkdir(exist_ok=True)
        cls.binary = cls.out / 'regression'
        cmd = ['gcc', '-std=c11', '-g', '-O1', '-fsanitize=address,undefined',
               '-fno-sanitize-recover=all', '-fno-omit-frame-pointer',
               '-ffunction-sections', '-fdata-sections', '-U__linux__', '-U__FreeBSD__',
               '-I../Common', '-I.', '-Iproof/frama-c/core/config', '-Iproof/frama-c/config',
               'core/bsd_socket_options.c', 'core/bsd_socket_misc.c', 'core/socket.c',
               'core/net.c', 'core/tcp_misc.c', '../Common/os_port_none.c',
               'proof/frama-c/core/test_fixes.c', '-Wl,--gc-sections', '-o', str(cls.binary)]
        with (cls.out / 'build.log').open('w') as stream:
            subprocess.run(cmd, cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT, check=True, timeout=60)

    def check_case(self, number):
        run = subprocess.run([str(self.binary), str(number)], cwd=ROOT,
                             capture_output=True, text=True, timeout=30)
        (self.out / (str(number) + '.log')).write_text(run.stdout + run.stderr)
        self.assertEqual(run.returncode, 0, run.stderr)

    def test_ipv6_return_and_flags(self): self.check_case(0)
    def test_both_keep_alive_ranges(self): self.check_case(1)
    def test_both_timeval_ranges_and_zero_behavior(self): self.check_case(2)
    def test_all_option_lengths_and_header_offsets(self): self.check_case(3)
