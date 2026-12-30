"""Focused spelling-projection checks; no general ACSL equivalence claim."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('original_spelling', Path(__file__).resolve().parent.parent/'original-body-adapter-v5/upstream/original_spelling.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

NORMAL = '''union __anonunion_2 { unsigned char b[6]; unsigned short w[3]; };
struct __anonstruct_Address_1 { union __anonunion_2 __anonCompField1; };
typedef struct __anonstruct_Address_1 Address;
'''
SOURCE = 'typedef struct { union { unsigned char b[6]; unsigned short w[3]; }; } Address;'
BODY = r'ensures \initialized(&\old(p)->__anonCompField1.b[0 .. 5]); assigns p->__anonCompField1.b[0 .. 5];'


class ProjectionTests(unittest.TestCase):
    def test_promoted_fields_exact_edits(self):
        out, audit = m.project_with_audit(BODY, NORMAL, {'x.h': SOURCE})
        self.assertEqual(out, BODY.replace('__anonCompField1.', ''))
        self.assertEqual(len(audit['edits']), 2)
        self.assertEqual(audit['generated_fields']['__anonCompField1']['source_parent_alias'], 'Address')
        self.assertEqual(m.project('assigns x;', NORMAL, {'x.h': SOURCE}), 'assigns x;')

    def test_dot_chain_and_whitespace(self):
        body = 'assigns object.addr.__anonCompField1 . b[0];'
        self.assertEqual(m.project(body, NORMAL, [SOURCE]), 'assigns object.addr. b[0];')

    def test_literals_and_comments_not_projected(self):
        body = BODY + '\n// __anonCompField1.b\n/* __anonCompField1 */ "__anonCompField1.b"'
        result = m.project(body, NORMAL, [SOURCE])
        self.assertTrue(result.endswith('// __anonCompField1.b\n/* __anonCompField1 */ "__anonCompField1.b"'))

    def test_original_identifier_collision(self):
        with self.assertRaisesRegex(m.ProjectionError, 'collides'):
            m.project(BODY, NORMAL, [SOURCE, 'int __anonCompField1;'])

    def test_named_member_not_promotion(self):
        source = SOURCE.replace('}; } Address;', '} named; } Address;')
        with self.assertRaisesRegex(m.ProjectionError, 'witness'):
            m.project(BODY, NORMAL, [source])

    def test_ambiguous_source_witness(self):
        with self.assertRaisesRegex(m.ProjectionError, 'got 2'):
            m.project(BODY, NORMAL, [SOURCE, SOURCE.replace('unsigned short w[3];', 'unsigned short w[3]; int extra;')])

    def test_source_field_type_and_extent_checked(self):
        for source in [SOURCE.replace('b[6]', 'b[7]'), SOURCE.replace('unsigned char', 'signed char')]:
            with self.subTest(source=source), self.assertRaisesRegex(m.ProjectionError, 'witness'):
                m.project(BODY, NORMAL, [source])

    def test_guarded_source_fields_are_only_lexical_witness(self):
        source = SOURCE.replace('unsigned short w[3];', '\n#if ENABLED\nunsigned short w[3];\n#endif\n')
        self.assertEqual(m.project(BODY, NORMAL, [source]), BODY.replace('__anonCompField1.', ''))

    def test_unknown_member_and_nonaccess_rejected(self):
        for body in ['assigns p->__anonCompField1.missing;', 'requires __anonCompField1 == 0;', 'assigns p->__anonCompField1;']:
            with self.subTest(body=body), self.assertRaisesRegex(m.ProjectionError, 'occurrence'):
                m.project(body, NORMAL, [SOURCE])

    def test_missing_and_duplicate_normalized_declaration(self):
        with self.assertRaisesRegex(m.ProjectionError, 'Missing normalized'):
            m.project(BODY, '', [SOURCE])
        with self.assertRaisesRegex(m.ProjectionError, 'Duplicate normalized'):
            m.project(BODY, NORMAL + NORMAL, [SOURCE])

    def test_anonymous_type_spellings_fail_closed(self):
        for kind in ['struct __anonstruct_Address_1', 'union __anonunion_2', 'enum __anonenum_3']:
            with self.subTest(kind=kind), self.assertRaisesRegex(m.ProjectionError, 'anonymous composite/enum'):
                m.project('requires sizeof(' + kind + ') > 0;', NORMAL, [SOURCE])

    def test_packed_macro_requires_all_matching_definitions(self):
        source = SOURCE.replace('struct {', '__packed_struct {').replace('union {', '__packed_union {')
        definitions = '#define __packed_struct struct __attribute__((packed))\n#define __packed_union union __attribute__((__packed__))\n'
        self.assertEqual(m.project(BODY, NORMAL, [source, definitions]), BODY.replace('__anonCompField1.', ''))
        with self.assertRaisesRegex(m.ProjectionError, 'Missing source definition'):
            m.project(BODY, NORMAL, [source])
        with self.assertRaisesRegex(m.ProjectionError, 'Unsupported packed macro'):
            m.project(BODY, NORMAL, [source, definitions + '#define __packed_union struct\n'])

    def test_static_renames_rejected_even_with_variable_collision(self):
        normal = 'static int local_0(int n) { return n; }'
        source = 'int local_0; static int local(int n) { return n; }'
        with self.assertRaisesRegex(m.ProjectionError, 'static rename'):
            m.project('function local_0: contract: assigns \\nothing;', normal, [source])
        self.assertEqual(m.project('function local: contract: assigns \\nothing;', normal.replace('local_0','local'), [source]),
                         'function local: contract: assigns \\nothing;')

    def test_tagged_type_declaration_is_not_anonymous_member(self):
        with self.assertRaisesRegex(m.ProjectionError, 'witness'):
            m.project(BODY, NORMAL, [SOURCE.replace('union {', 'union Named {')])

    def test_macro_identifier_collision_rejected(self):
        with self.assertRaisesRegex(m.ProjectionError, 'collides'):
            m.project(BODY, NORMAL, [SOURCE, '#define __anonCompField1 something\n'])

    def test_unrelated_conditional_composite_not_parsed(self):
        unrelated = 'struct Unrelated {\n#if A\n union {\n#else\n struct {\n#endif\n int x; }; };'
        self.assertEqual(m.project(BODY, NORMAL, [SOURCE, unrelated]), BODY.replace('__anonCompField1.', ''))

    def test_static_prototype_rename_rejected(self):
        with self.assertRaisesRegex(m.ProjectionError, 'static rename'):
            m.project('function local_0: contract: assigns \\nothing;',
                      'static int local_0(int n);', ['static int local(int n);'])

    def test_wrong_input_shape_rejected(self):
        with self.assertRaises(TypeError):
            m.project(BODY, NORMAL, SOURCE)


if __name__ == '__main__':
    unittest.main()
