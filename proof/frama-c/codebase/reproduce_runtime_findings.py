#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Reproduce three reviewed runtime defects in exact extracted function bodies.

Uses real headers and isolated native executables, not a whole-application proof.
The HTTP header-addition callee is stubbed; the formatter defect precedes it.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import sys

# Intended installed location: proof/frama-c/codebase/reproduce_runtime_findings.py
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import verify_codebase as driver
ROOT = driver.ROOT

CASES = [
    ('spinlock', 'mibs/mib_common.c', 'mibTestAndIncSpinLock',
     '#include "core/net.h"\n#include "mibs/mib_common.h"\n',
     'int main(void) { int32_t n=INT32_MAX; return mibTestAndIncSpinLock(&n,INT32_MAX,TRUE); }\n',
     'undefined', 'signed integer overflow'),
    ('content_length_profile', 'http/http_client.c', 'httpClientSetContentLength',
     '#include "core/net.h"\n#include "http/http_client.h"\n'
     'error_t httpClientAddHeaderField(HttpClientContext *context,const char_t *name,const char_t *value) { return NO_ERROR; }\n',
     'int main(void) { static HttpClientContext c; c.requestState=HTTP_REQ_STATE_FORMAT_HEADER; return httpClientSetContentLength(&c,SIZE_MAX); }\n',
     'address,undefined', None),
    ('content_length_linux', 'http/http_client.c', 'httpClientSetContentLength',
     '#include "core/net.h"\n#include "http/http_client.h"\n'
     'error_t httpClientAddHeaderField(HttpClientContext *context,const char_t *name,const char_t *value) { return NO_ERROR; }\n',
     'int main(void) { static HttpClientContext c; c.requestState=HTTP_REQ_STATE_FORMAT_HEADER; return httpClientSetContentLength(&c,SIZE_MAX); }\n',
     'address,undefined', 'stack-buffer-overflow'),
    ('signed_decode', 'snmp/snmp_agent_message.c', 'snmpDecodeInt32',
     '#include "core/net.h"\n#include "snmp/snmp_agent.h"\n',
     'int main(void) { const uint8_t src[]={0xFF}; int32_t n=0; return snmpDecodeInt32(src,1,&n); }\n',
     'undefined', 'left shift of negative value'),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', type=Path, default=HERE / 'out-runtime-reproduction',
                    help='new output directory')
    args = ap.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    results = []
    for slug, file, name, headers, main_source, sanitizer, expected in CASES:
        text = (ROOT / file).read_text()
        functions = driver.invmod.definitions(text)
        function = next(f for f in functions if f['name'] == name)
        body = text[function['start']:function['end']]
        folder = out / slug
        folder.mkdir()
        source = folder / 'reproduction.c'
        source.write_text(headers + '\n' + body + '\n' + main_source)
        config = folder / 'config'
        config.mkdir()
        overrides = driver.entry_overrides(file, text, min(f['start'] for f in functions))
        config_text = '#include "' + str(HERE / 'config/net_config.h') + '"\n'
        config_text += ''.join('#undef ' + key + '\n#define ' + key + ' ' + value + '\n'
                               for key, value in overrides.items())
        (config / 'net_config.h').write_text(config_text)
        flags = driver.native_flags(file, ROOT.parent / 'Common', config)
        if slug.endswith('_linux'):
            flags = [f for f in flags if f not in ('-U__linux__', '-U__FreeBSD__')]
        command = ['gcc', '-std=c11', '-Wall', '-Wformat=2', '-g', '-O1',
                   '-fsanitize=' + sanitizer, '-fno-sanitize-recover=all',
                   *flags, str(source), '-o', str(folder / 'reproduction')]
        (folder / 'build-command.txt').write_text(shlex.join(command) + '\n')
        build = subprocess.run(command, cwd=ROOT, text=True, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, timeout=60)
        (folder / 'build.log').write_text(build.stdout)
        if build.returncode:
            raise RuntimeError('Harness compilation failed: ' + str(folder / 'build.log'))
        run = subprocess.run([str(folder / 'reproduction')], cwd=ROOT, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=15)
        (folder / 'run.log').write_text(run.stdout)
        observed = expected in run.stdout and run.returncode != 0 if expected else (
            '-Wformat=' in build.stdout and 'size_t' in build.stdout)
        record = {'case': slug, 'file': file, 'function': name,
                  'source_sha256': driver.digest(ROOT / file),
                  'extracted_function_sha256': hashlib.sha256(body.encode()).hexdigest(),
                  'expected_diagnostic': expected or 'size_t format type mismatch',
                  'observed_expected_diagnostic': observed, 'exit_code': run.returncode}
        results.append(record)
        print(slug + ': ' + ('reproduced' if observed else 'NOT reproduced'))
    (out / 'results.json').write_text(json.dumps(results, indent=2) + '\n')
    return 0 if all(r['observed_expected_diagnostic'] for r in results) else 1


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print(str(error), file=sys.stderr)
        raise SystemExit(2)
