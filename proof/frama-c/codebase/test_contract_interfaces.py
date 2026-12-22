import json
from pathlib import Path
import tempfile
import unittest
import contract_interfaces as ci


class ContractInterfacesTests(unittest.TestCase):
    def test_nested_branches_and_annotation_guards_are_preserved(self):
        source = '#if FEATURE\n#else\n#if PORT\n/*@ requires x > 0; assigns \\nothing; */\n#endif\nint f(int x) { return x; }\n#endif\n'
        fn = {'name':'f', 'start':source.index('int f'), 'signature':'int f(int x)'}
        text = ci.attached_contract(source,fn)
        self.assertIn('#if FEATURE\n#else\n#if PORT\n',text)
        self.assertTrue(text.endswith('int f(int x);\n#endif\n#endif\n'))
        self.assertNotIn('return',text)

    def test_identical_contracts_use_their_own_trace_guard(self):
        source = '#define TRACE_LEVEL TCP_TRACE_LEVEL\n/*@ assigns \\nothing; */\nint first(void) {return 1;}\n#if TRACE_LEVEL < TRACE_LEVEL_DEBUG\n/*@ assigns \\nothing; */\n#endif\nvoid last(void) {}'
        fn = {'name':'last','start':source.index('void last'), 'signature':'void last(void)'}
        self.assertIn('#if (TCP_TRACE_LEVEL) < TRACE_LEVEL_DEBUG',ci.attached_contract(source,fn))

    def test_unattached_specification_is_rejected(self):
        text = '/*@ assigns \\nothing; */\nint another;\nint f(void) {return 0;}'
        fn = {'name':'f','start':text.index('int f'), 'signature':'int f(void)'}
        with self.assertRaises(ValueError):ci.attached_contract(text,fn)

    def test_import_only_external_called_contracts_and_guarded_includes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary)
            source='#if OPTIONAL\n#include "optional.h"\n#endif\n/*@ assigns \\nothing; */\nint callee(int n) {return n;}\n'
            (root/'callee.c').write_text(source)
            (root/'caller.c').write_text('int caller(void) {return callee(3);}')
            manifest=root/'manifest.json';manifest.write_text(json.dumps([{'source':'callee.c','name':'callee'}]))
            fn={'file':'callee.c','name':'callee','start':source.index('int callee'),'signature':'int callee(int n)'}
            engine=ci.ContractInterfaces(root,{'functions':[fn]},manifest)
            item=engine.generate(['caller.c'],root/'out')
            text=Path(item['path']).read_text()
            self.assertIn('#if OPTIONAL\n#include "optional.h"\n#endif',text)
            self.assertIn('int callee(int n);',text)
            self.assertNotIn('return',text)
            self.assertIsNone(engine.generate(['callee.c'],root/'out-self'))

    def test_ambiguous_definition_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);manifest=root/'manifest.json'
            manifest.write_text('[{"source":"f.c","name":"f"}]')
            fn={'file':'f.c','name':'f','signature':'int f(void)'}
            with self.assertRaises(ValueError):ci.ContractInterfaces(root,{'functions':[fn,fn]},manifest)
