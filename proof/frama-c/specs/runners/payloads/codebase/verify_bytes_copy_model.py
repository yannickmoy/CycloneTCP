"""Compare a literal evaluation of the installed Bytes copy definition with C.

This diagnostic neither changes the model nor uses a contradictory theorem to
prove a C property. It deliberately does not certify any production function.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--out', type=Path, required=True)
p.add_argument('--theory', type=Path, default=Path('/opt/frama-c/share/frama-c/share/wp/why3/frama_c_wp/membytes_le.mlw'))
args = p.parse_args()
out, theory = args.out.resolve(), args.theory.resolve()
out.mkdir()
text = theory.read_text()
start = text.index('  function memcpy\n')
end = text.index('  predicate eqmem', start)
definition = text[start:end]
assert 'bwrite_seq (get msrc psrc.base)' in definition, 'Definition changed: review this diagnostic before use'
assert 'to_seq msrc[psrc.base] psrc.offset size' in definition
(out / 'installed-definition.txt').write_text(definition)
driver = theory.parents[2] / 'membytes_le.driver'
assert 'frama_c_wp.membytes_le.MemBytes' in driver.read_text()
source = out / 'native-control.c'
source.write_text('''#include <assert.h>
#include <stdio.h>
typedef struct { unsigned char value; } Cell;
int main(void) {
 Cell source[3] = {{7}, {8}, {9}};
 Cell first[3] = {{1}, {2}, {3}};
 Cell second[3] = {{1}, {2}, {3}};
 first[0] = source[0];
 second[0] = source[1];
 assert(first[0].value == 7 && first[1].value == 2 && first[2].value == 3);
 assert(second[0].value == 8 && second[1].value == 2 && second[2].value == 3);
 printf("%d %d %d\\n%d %d %d\\n", first[0].value, first[1].value, first[2].value,
        second[0].value, second[1].value, second[2].value);
 return 0;
}
''')
paths = [Path(__file__).resolve(), theory, driver, source]
def hashes():
    return {str(x): hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}
before = hashes()
command = ['gcc', '-std=c11', '-O0', '-fsanitize=undefined', '-fno-sanitize-recover=all', str(source), '-o', str(out / 'native-control')]
subprocess.run(command, check=True, capture_output=True)
native = subprocess.check_output([str(out / 'native-control')], text=True)
assert native == '7 2 3\n8 2 3\n'
memory = {'source': {0: 7, 1: 8, 2: 9}, 'target': {0: 1, 1: 2, 2: 3}}
def literal_copy(source_offset, size):
    result = copy.deepcopy(memory)
    result['target'] = memory['source'].copy()
    # The installed to_seq takes a start and exclusive end; memcpy passes size.
    for i, j in enumerate(range(source_offset, size)):
        result['target'][i] = memory['source'][j]
    return [result['target'][i] for i in range(3)]
results = [literal_copy(0, 1), literal_copy(1, 1)]
expected = [[7, 2, 3], [8, 2, 3]]
assert results != expected and results[0][1] != expected[0][1]
after = hashes()
assert before == after
record = {'scope': 'Direct finite-map evaluation of the displayed installed definition and an independent native C aggregate-copy control. No model or axioms modified; no production proof certified.',
          'inputs_before': before, 'inputs_after': after, 'inputs_unchanged': True,
          'native_command': command, 'native_stdout': native,
          'compiler': subprocess.check_output(['gcc', '--version'], text=True).splitlines()[0],
          'memory': memory, 'source_offsets': [0, 1], 'destination_offset': 0, 'size': 1,
          'literal_definition_results': results, 'expected_native_results': expected,
          'observations': ['The target block starts from the source block, so bytes outside the copy can change.',
                           'The exclusive end supplied to to_seq is size, so a nonzero source offset also changes the copied length.']}
(out / 'result.json').write_text(json.dumps(record, indent=2) + '\n')
print('Confirmed definition/native discrepancy; installed theory unchanged.')
