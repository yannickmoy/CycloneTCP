"""Copy only the nine mapped header follow-up commands, preserving every flag."""
from pathlib import Path
import argparse
import hashlib
import json
import os

p = argparse.ArgumentParser()
p.add_argument('--evidence', type=Path, required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
e = a.evidence.resolve()
a.out.mkdir()
source = json.loads((e / 'plans1/schedule.json').read_text())
selection = {
    'assessment': ['context-ipv6DumpHeader', 'independent-ipv6DumpHeader'],
    'final': ['context-ipv6DumpHeader', 'independent-ipv6DumpHeader'],
    'controls': ['negativeHeaderPointer', 'negativeHeaderInitialization', 'false-eva-falseHeader', 'false-wp-falseHeader'],
    'callers': ['modular-dumpIpv6Header']
}
phases, comparisons = {}, []
for phase, names in selection.items():
    phases[phase] = []
    for name in names:
        rows = [r for r in source['phases'][phase] if r['name'] == name]
        assert len(rows) == 1, (phase, name)
        row = rows[0]
        old = e / 'plans1' / row['analysis']
        new = a.out / row['analysis']
        new.write_bytes(old.read_bytes())
        assert new.read_bytes() == old.read_bytes()
        phases[phase].append(row)
        comparisons.append({'phase': phase, 'name': name, 'old': str(old), 'new': str(new),
            'sha256': hashlib.sha256(new.read_bytes()).hexdigest(), 'analysis_argv_unchanged': True})
assert len(comparisons) == 9
schedule = {'order': ['ipv6DumpHeader'], 'phases': phases,
    'limitations': ['Header fixed-byte requirements only; unchanged analysis selectors/limits/models. No formatter rerun or aggregate numerator.',
        'Initial independent support results must pass exact source/profile/contract identity checks. No initialization bridge from byte requirements to typed loads.']}
(a.out / 'schedule.json').write_text(json.dumps(schedule, indent=2) + '\n')
(a.out / 'analysis-lineage.json').write_text(json.dumps(comparisons, indent=2) + '\n')
os.sync()
print('Nine exact follow-up analysis arrays prepared', flush=True)
