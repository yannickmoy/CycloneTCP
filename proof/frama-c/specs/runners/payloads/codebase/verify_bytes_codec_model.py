"""Compare installed unsigned codec definitions with native little-endian storage.

This evaluates extracted literal expressions. It does not import the theory's
lemmas into a solver, change the installed model, or certify production code.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--out', type=Path, required=True)
p.add_argument('--theory', type=Path, default=Path('/opt/frama-c/share/frama-c/share/wp/why3/frama_c_wp/membytes_le.mlw'))
p.add_argument('--expect', choices=['discrepancy', 'match'], default='discrepancy')
args = p.parse_args()
out, theory = args.out.resolve(), args.theory.resolve()
out.mkdir()
text = theory.read_text()
cint = theory.parent / 'cint.mlw'
sequence = theory.parent / 'sequence.mlw'
driver = theory.parents[2] / 'membytes_le.driver'
assert 'frama_c_wp.membytes_le.ValueCodec' in driver.read_text()
bound_match = re.search(r'let constant max_uint128: int = (0x[0-9a-fA-F]+)', cint.read_text())
assert bound_match and int(bound_match[1], 16) == 1 << 128
assert 'predicate is_uint128(x:int) = 0 <= x < max_uint128' in cint.read_text()


def definition(name):
    start = text.index('  function ' + name + ' ')
    rest = text[start:]
    stop = re.search(r'\n  (?:function|lemma) ', rest[1:])
    assert stop
    return rest[:stop.start() + 1]


def normalized(s):
    return re.sub(r'\s+', '', s)


codecs = {}
for width in [8, 16, 32, 64, 128]:
    decode = definition('decode_uint' + str(width))
    pattern = re.search(r'match s with\s*\| (.*?) ->', decode, re.S)
    expected_pattern = ''.join('L.Cons b' + str(i) + ' (' for i in range(width // 8)) + 'L.Nil' + ')' * (width // 8)
    assert pattern and normalized(pattern[1]) == normalized(expected_pattern), 'Unrecognized decoding constructor order'
    encode = definition('encode_uint' + str(width))
    terms = re.findall(r'b(\d+)\s*\*\s*(0x[0-9a-fA-F]+)', decode)
    assert [int(i) for i, _ in terms] == list(range(width // 8))
    rhs = re.search(r'->\s*(.*?)\s*\| _ -> 0\s*end', decode, re.S)
    assert rhs and normalized(rhs[1]) == normalized(' + '.join('b' + i + ' * ' + weight for i, weight in terms))
    expressions = re.findall(r'\(L\.Cons\s+\(mod\s+(v|\(div v 0x[0-9a-fA-F]+\))\s+0x100\)', encode)
    assert len(expressions) == width // 8
    body = encode.split(' : seq int =', 1)[1]
    rebuilt = ''.join('(L.Cons (mod ' + expr + ' 0x100)' for expr in expressions) + ' L.Nil' + ')' * len(expressions)
    assert normalized(body) == normalized(rebuilt), 'Unrecognized encoding expression'
    divisors = [1 if expr == 'v' else int(re.search(r'0x[0-9a-fA-F]+', expr)[0], 16) for expr in expressions]
    weights = [int(weight, 16) for _, weight in terms]
    codecs[width] = {'encoder_divisors': divisors, 'decoder_weights': weights, 'encode_definition': encode, 'decode_definition': decode}
    (out / ('uint' + str(width) + '-definitions.txt')).write_text(encode + '\n' + decode)

values = sorted({0, (1 << 128) - 1, *[1 << bit for bit in range(128)], *[(1 << width) - 1 for width in [8, 16, 32, 64]]})
source = out / 'native-control.c'
initializers = ',\n'.join(' (((unsigned __int128)UINT64_C(' + str(value >> 64) + ')) << 64) | UINT64_C(' + str(value & ((1 << 64) - 1)) + ')' for value in values)
source.write_text('''#include <assert.h>
#include <stdint.h>
#include <inttypes.h>
#include <stdio.h>
_Static_assert(sizeof(unsigned __int128) == 16, "Reviewed 128-bit storage profile");
int main(void) {
 unsigned __int128 values[] = {
''' + initializers + '''
 };
 for (unsigned i = 0; i < sizeof(values) / sizeof(values[0]); ++i) {
  unsigned __int128 value = values[i];
  const unsigned char *bytes = (const unsigned char *)&value;
  printf("%" PRIu64 " %" PRIu64, (uint64_t)(value >> 64), (uint64_t)value);
  for (unsigned j = 0; j < 16; ++j) printf(" %u", (unsigned)bytes[j]);
  puts("");
 }
 return 0;
}
''')
paths = [Path(__file__).resolve(), theory, cint, sequence, driver, source]

def hashes():
    return {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}

before = hashes()
command = ['gcc', '-std=gnu11', '-O0', '-Wall', '-Wextra', '-Werror', '-fsanitize=undefined', '-fno-sanitize-recover=all', str(source), '-o', str(out / 'native-control')]
subprocess.run(command, check=True, capture_output=True)
native = subprocess.check_output([str(out / 'native-control')], text=True)
(out / 'native-stdout.txt').write_text(native)
lines = native.splitlines()
assert len(lines) == len(values)
native_bytes = {}
for value, line in zip(values, lines):
    parts = [int(x) for x in line.split()]
    assert len(parts) == 18 and ((parts[0] << 64) | parts[1]) == value
    assert parts[2:] == list(value.to_bytes(16, 'little')), 'Native storage is not the reviewed little-endian profile'
    native_bytes[value] = parts[2:]

results = {}
for width, codec in codecs.items():
    cases = []
    for value in values:
        if value >= 1 << width:
            continue
        expected = native_bytes[value][:width // 8]
        encoded = [(value // divisor) % 256 for divisor in codec['encoder_divisors']]
        decoded_native = sum(byte * weight for byte, weight in zip(expected, codec['decoder_weights']))
        roundtrip = sum(byte * weight for byte, weight in zip(encoded, codec['decoder_weights']))
        cases.append({'value': str(value), 'native_bytes': expected, 'literal_encoded_bytes': encoded, 'literal_decoded_native': str(decoded_native), 'literal_roundtrip': str(roundtrip), 'encoding_matches': encoded == expected, 'decoding_matches': decoded_native == value, 'roundtrip_matches': roundtrip == value})
    counts = {key: sum(not case[key] for case in cases) for key in ['encoding_matches', 'decoding_matches', 'roundtrip_matches']}
    results[str(width)] = {'case_count': len(cases), 'mismatch_counts': counts, 'cases': cases, **codec}
    if width < 128:
        assert not any(counts.values()), 'A lower-width control failed'
if args.expect == 'discrepancy':
    assert all(results['128']['mismatch_counts'].values()), 'The examined discrepancy changed; review the diagnostic'
else:
    assert not any(results['128']['mismatch_counts'].values()), 'Candidate fails finite native comparisons'
after = hashes()
assert before == after
record = {'scope': 'Literal unsigned codec expressions compared with native C storage; finite controls, not a proof of model consistency or production correctness. No model lemmas imported into a solver.', 'inputs_before': before, 'inputs_after': after, 'inputs_unchanged': True, 'native_command': command, 'compiler': subprocess.check_output(['gcc', '--version'], text=True).splitlines()[0], 'endianness': 'little', 'max_uint128': str(1 << 128), 'results': results, 'expected_outcome': args.expect}
(out / 'result.json').write_text(json.dumps(record, indent=2) + '\n')
print('Native codec comparison:', {width: result['mismatch_counts'] for width, result in results.items()})
