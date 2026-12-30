"""Adversarial inference regressions: losing an observable write must not imply purity."""
import unittest
try:
    import add_contracts as m
except ModuleNotFoundError as error:
    if error.name not in ('tree_sitter', 'tree_sitter_c'):
        raise
    raise unittest.SkipTest('Install contract_requirements.txt to test the optional contract generator')


def analyze(source):
    entries = m.inventory.definitions(source)
    occurrences = {}
    for fn in entries:
        occurrences[fn['name']] = occurrences.get(fn['name'], 0) + 1
        fn.update(file='sample.c', id=f"sample.c:{fn['name']}:{occurrences[fn['name']]}")
    functions, _ = m.collect({'sample.c': source.encode()}, {'functions': entries})
    analyzer = m.Analyzer({'sample.c': source.encode()}, functions)
    analyzer.infer()
    return {f.name: f for f in functions}


class FrameInferenceTests(unittest.TestCase):
    def test_mutable_parameter_can_be_read_only(self):
        f = analyze('int f(int *p) { return *p; }')['f']
        self.assertFalse(f.unknown)
        self.assertFalse(f.effects)
        self.assertIn('assigns \\nothing;', m.contract([f], ['p'])[0])

    def test_pointer_constness_does_not_hide_cast_write(self):
        f = analyze('void f(const int *p) { *((int *)p) = 2; }')['f']
        self.assertFalse(f.unknown)
        self.assertEqual(f.effects, {(0, '[..]')})

    def test_scalar_field_preserved_and_local_writes_excluded(self):
        f = analyze('void f(S *p) { int x = 1; x++; p->value = x; }')['f']
        self.assertEqual(f.effects, {(0, '->value')})

    def test_header_frame_does_not_require_complete_struct_layout(self):
        f = analyze('void f(S *p) { p->value = 1; }')['f']
        annotation, _ = m.contract([f], ['p'], header=True)
        self.assertIn('assigns ((char *)p)[..];', annotation)
        self.assertNotIn('->value', annotation)

    def test_nested_pointer_is_not_covered_by_parent_object(self):
        f = analyze('void f(S *p) { p->next->value = 1; }')['f']
        self.assertTrue(f.unknown)
        self.assertNotIn('assigns', m.contract([f], ['p'])[0].split('//Write')[0])

    def test_pointer_rebinding_prevents_wrong_prestate_frame(self):
        f = analyze('void f(int *p, int *q) { p = q; *p = 1; }')['f']
        self.assertTrue(f.unknown)

    def test_pointer_address_escape_prevents_wrong_prestate_frame(self):
        f = analyze('void f(S *p) { change(&p); p->value = 1; }')['f']
        self.assertTrue(f.unknown)

    def test_alias_to_subobject_widens_to_original_block(self):
        f = analyze('void f(S *p) { T *q = (T *)&p->inner; q->value = 1; }')['f']
        self.assertEqual(f.effects, {(0, '[..]')})
        self.assertFalse(f.unknown)

    def test_call_effects_are_translated_to_actual_argument(self):
        functions = analyze('void set(S *p) { p->value = 1; }\n'
                            'void f(S *a, S *b) { set(b); }')
        self.assertEqual(functions['f'].effects, {(1, '->value')})
        self.assertFalse(functions['f'].unknown)

    def test_callee_writes_to_local_do_not_escape(self):
        f = analyze('void set(S *p) { p->value = 1; }\n'
                    'void f(void) { S local; set(&local); }')['f']
        self.assertFalse(f.unknown)
        self.assertFalse(f.effects)

    def test_indirect_call_never_becomes_pure(self):
        f = analyze('void f(S *p) { p->callback(p); }')['f']
        self.assertTrue(f.unknown)
        self.assertTrue(f.exits)
        self.assertFalse(f.terminates)

    def test_object_like_alias_to_sprintf_is_not_a_pure_call(self):
        f = analyze('#define format sprintf\nvoid f(char *p) { format(p, "x"); }')['f']
        self.assertTrue(f.unknown)

    def test_function_macro_wrapping_impure_alias_is_not_pure(self):
        f = analyze('#define format sprintf\n#define wrapped(p) format(p, "x")\n'
                    'void f(char *p) { wrapped(p); }')['f']
        self.assertTrue(f.unknown)

    def test_assignment_macro_is_not_a_read_only_function(self):
        f = analyze('#define SET(p) (*(p) = 1)\nvoid f(int *p) { SET(p); }')['f']
        self.assertTrue(f.unknown)

    def test_recursive_call_graph_does_not_claim_termination(self):
        functions = analyze('int f(int x) { return g(x); }\nint g(int x) { return f(x); }')
        for f in functions.values():
            self.assertFalse(f.unknown)
            self.assertFalse(f.effects)
            self.assertFalse(f.terminates)

    def test_loop_hidden_in_macro_does_not_claim_termination(self):
        f = analyze('#define WAIT(x) while(x) {}\nvoid f(int x) { WAIT(x); }')['f']
        self.assertFalse(f.terminates)

    def test_local_definition_overrides_library_name_in_macro(self):
        f = analyze('int strlen(char *p) { *p = 1; return 0; }\n'
                    '#define LENGTH(p) strlen(p)\nint f(char *p) { return LENGTH(p); }')['f']
        self.assertTrue(f.unknown)

    def test_loop_is_not_automatically_certified_terminating(self):
        f = analyze('int f(int x) { while(x) { } return x; }')['f']
        self.assertFalse(f.terminates)

    def test_conditional_fields_use_a_configuration_independent_frame(self):
        f = analyze('void f(S *p) {\n#if A\np->a = 1;\n#else\np->b = 2;\n#endif\n}')['f']
        self.assertEqual(f.effects, {(0, '[..]')})

    def test_static_state_is_not_mistaken_for_automatic_local(self):
        f = analyze('void f(void) { static int x; x++; }')['f']
        self.assertTrue(f.unknown)

    def test_effectful_vla_parameter_is_not_ignored(self):
        f = analyze('void f(int p[change()]) { }')['f']
        self.assertTrue(f.unknown)


if __name__ == '__main__':
    unittest.main()
