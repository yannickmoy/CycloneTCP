"""Runtime census parser and input-closure regressions; no proof acceptance."""
import importlib.util
import os
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('runtime_inputs', Path(__file__).with_name('runtime_inputs.py'))
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)

class RuntimeInputsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write(self, name, data=b''):
        p = self.root/name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else data.encode())
        return p

    def test_local_source_legacy_and_cache_included(self):
        source=self.write('tools/a.py','x=1')
        legacy=self.write('tools/a.pyc',b'old')
        cache=self.write('tools/__pycache__/a.cpython-311.pyc',b'cache')
        optimization=self.write('tools/__pycache__/a.cpython-311.opt-1.pyc',b'optimized')
        self.assertEqual(m.python_cache_inputs([source]),{source,legacy,cache,optimization})

    def test_tree_follows_links_without_cycles_and_keeps_bytecode(self):
        target=self.write('a/__pycache__/x.pyc',b'cache')
        (self.root/'a/loop').symlink_to(self.root/'a',target_is_directory=True)
        (self.root/'other').symlink_to(self.root/'a',target_is_directory=True)
        self.assertEqual(m.files_under(self.root),{target})

    def test_missing_tree_fails(self):
        with self.assertRaises(m.DiscoveryError):m.files_under(self.root/'missing')

    def test_hash_change_is_observed(self):
        p=self.write('input',b'before');c=m.Census((p,),{})
        before=c.hashes();p.write_bytes(b'after');self.assertNotEqual(before,c.hashes())

    def test_missing_captured_file_fails(self):
        p=self.write('input');c=m.Census((p,),{});p.unlink()
        with self.assertRaises(FileNotFoundError):c.hashes()

    def test_ldd_parses_loader_and_transitive_paths(self):
        a=self.write('liba.so');b=self.write('loader.so')
        text=f'linux-vdso.so.1 (0x123)\n liba.so => {a} (0x123)\n {b} (0x456)\n'
        self.assertEqual(m.parse_ldd(text),{a,b})

    def test_ldd_missing_dependency_rejected(self):
        with self.assertRaises(m.DiscoveryError):m.parse_ldd('libx.so => not found\n')
        with self.assertRaises(m.DiscoveryError):m.parse_ldd(f'{self.root}/absent (0x1)')

    def elf(self, dynamic, kind=3):
        h=bytearray(64);h[:6]=b'\x7fELF\x02\x01'
        struct.pack_into('<H',h,16,kind)
        struct.pack_into('<Q',h,32,64)
        struct.pack_into('<HH',h,54,56,1)
        ph=bytearray(56);struct.pack_into('<I',ph,0,2 if dynamic else 1)
        return self.write('binary',bytes(h+ph))

    def test_elf_dynamic_and_static_differ(self):
        self.assertTrue(m.elf_info(self.elf(True))['dynamic_segment'])
        self.assertFalse(m.elf_info(self.elf(False))['dynamic_segment'])

    def test_elf_relocatable_not_ldd_candidate(self):
        self.assertEqual(m.elf_info(self.elf(False,1)),{'kind':1,'dynamic_segment':False})

    def test_elf_invalid_and_nonelf(self):
        self.assertIsNone(m.elf_info(self.write('text','text')))
        with self.assertRaises(m.DiscoveryError):m.elf_info(self.write('bad',b'\x7fELF'))

    def test_script_direct_interpreter(self):
        p=self.write('script',f'#!{sys.executable}\n')
        self.assertEqual(m.script_interpreters(p,os.environ),{Path(sys.executable).resolve()})

    def test_env_interpreter_included(self):
        p=self.write('script','#!/usr/bin/env -S python3 -B\n')
        result=m.script_interpreters(p,os.environ)
        self.assertIn(Path('/usr/bin/env').resolve(),result)
        self.assertIn(m.resolve_tool('python3',os.environ),result)

    def test_unsupported_shebang_rejected(self):
        for line in ['#!/usr/bin/env -u X python3\n','#!/usr/bin/env X=1 python3\n']:
            with self.subTest(line=line),self.assertRaises(m.DiscoveryError):
                m.script_interpreters(self.write('script',line),os.environ)

    def test_driver_recursive_imports_and_cycle(self):
        conf=self.write('why3.conf','driver = "one"\n')
        one=self.write('share/drivers/one.drv','import "two.gen"\n')
        two=self.write('share/drivers/two.gen','import "one.drv"\n')
        files,records=m.why3_driver_inputs([conf],[self.root/'share'])
        self.assertEqual(files,{conf,one,two});self.assertEqual(len(records),3)

    def test_all_existing_driver_candidates_retained(self):
        conf=self.write('why3.conf','driver = "one"\n')
        a=self.write('one.drv');b=self.write('share/drivers/one.drv')
        files,_=m.why3_driver_inputs([conf],[self.root/'share'])
        self.assertEqual(files,{conf,a,b})

    def test_unresolved_driver_and_import_rejected(self):
        conf=self.write('why3.conf','driver = "one"\n')
        with self.assertRaises(m.DiscoveryError):m.why3_driver_inputs([conf],[])
        self.write('one.drv','import "missing.gen"\n')
        with self.assertRaises(m.DiscoveryError):m.why3_driver_inputs([conf],[])

    def test_unsupported_driver_syntax_rejected(self):
        conf=self.write('why3.conf','driver = bare_name\n')
        with self.assertRaises(m.DiscoveryError):m.why3_driver_inputs([conf],[])

    def test_explicit_external_driver_import(self):
        driver=self.write('external/custom.drv','import "extra.gen"\n')
        extra=self.write('external/extra.gen')
        files,_=m.why3_driver_inputs([],[],[driver])
        self.assertEqual(files,{driver,extra})

    def test_configured_prover_and_partial_path(self):
        binary=self.write('custom/prover','#!/bin/sh\n');binary.chmod(0o755)
        conf=self.write('why3.conf',f'[partial_prover]\npath = "{binary}"\n[prover]\ncommand = "{binary} %f"\n')
        files,records=m.configured_tool_inputs([conf],os.environ)
        self.assertEqual(files,{binary});self.assertEqual(len(records),2)
        self.assertEqual(records[1]['argv'],[str(binary),'%f'])

    def test_missing_configured_prover_fails(self):
        conf=self.write('why3.conf',f'[partial_prover]\npath = "{self.root}/absent"\n')
        with self.assertRaises(m.DiscoveryError):m.configured_tool_inputs([conf],os.environ)

    def test_shell_composition_config_fails(self):
        for command in ['/bin/sh -c true','/bin/true ; /bin/false','%e %f']:
            conf=self.write('why3.conf',f'[prover]\ncommand = "{command}"\n')
            with self.subTest(command=command),self.assertRaises(m.DiscoveryError):m.configured_tool_inputs([conf],os.environ)

    def fake_default_tools(self):
        for name in ['gcc','cpp','why3','python3','ldd']:
            p=self.write('bin/'+name,'#!/bin/sh\n');p.chmod(0o755)
        return {'PATH':str(self.root/'bin')}

    def test_absent_optional_default_solvers_allowed(self):
        env=self.fake_default_tools()
        tools,missing=m.default_tool_inputs(env)
        self.assertEqual(set(tools),{'gcc','cpp','why3','python3','ldd'})
        self.assertEqual(missing,['alt-ergo','z3','cvc5'])

    def test_available_optional_default_solver_captured(self):
        env=self.fake_default_tools();binary=self.write('bin/z3','#!/bin/sh\n');binary.chmod(0o755)
        tools,missing=m.default_tool_inputs(env)
        self.assertEqual(tools['z3'],binary);self.assertEqual(missing,['alt-ergo','cvc5'])

    def test_explicit_extra_solver_required(self):
        env=self.fake_default_tools()
        with self.assertRaises(m.DiscoveryError):m.default_tool_inputs(env,['z3'])

    def test_configured_absent_default_solver_still_required(self):
        env=self.fake_default_tools();conf=self.write('why3.conf','[prover]\ncommand = "z3 %f"\n')
        with self.assertRaises(m.DiscoveryError):m.configured_tool_inputs([conf],env)

if __name__ == '__main__':unittest.main()
