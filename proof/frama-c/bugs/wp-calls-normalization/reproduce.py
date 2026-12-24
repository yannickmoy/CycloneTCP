#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Reproduce WP calls-annotation handling after expression normalization."""
import argparse,collections,hashlib,json,os,pathlib,shlex,shutil,subprocess
HERE=pathlib.Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--out',type=pathlib.Path,default=HERE/'out-reproduction')
args=parser.parse_args();out=args.out.resolve();out.mkdir(parents=True,exist_ok=False)
frama=shutil.which('frama-c') or '/opt/frama-c/bin/frama-c'
version=subprocess.check_output([frama,'-version'],text=True).strip()
results={}
for name in ['direct','shifted','compound','explicit_temporary']:
 folder=out/name;folder.mkdir()
 command=[frama,str(HERE/'repro.c'),'-machdep','x86_64','-wp','-wp-fct',name,
          '-wp-prover','qed','-wp-report-json',str(folder/'report.json'),
          '-print','-ocode',str(folder/'normalized.c')]
 (folder/'command.txt').write_text(shlex.join(command)+'\n')
 with (folder/'proof.log').open('w') as stream:
  status=subprocess.run(command,cwd=HERE,stdout=stream,stderr=subprocess.STDOUT,timeout=30).returncode
 log=(folder/'proof.log').read_text();goals=json.loads((folder/'report.json').read_text())
 selected=[g for g in goals if g['function']==name]
 result={'exit_code':status,'goals':len(selected),'valid':sum(g['passed'] is True for g in selected),
         'unknown_callee':'Unknown callee' in log,'missing_calls':"Missing 'calls'" in log,
         'failed':[g['goal'] for g in selected if not g['passed']]}
 results[name]=result
 assert status==0
 if name in ['direct','explicit_temporary']:
  assert selected and result['valid']==result['goals'] and not result['unknown_callee'],result
 else:assert result['missing_calls'] and result['unknown_callee'] and result['valid']<result['goals'],result
 print(name,result,flush=True)
(out/'results.json').write_text(json.dumps({'frama_c':version,'machdep':'x86_64','scope':'WP contract/call-target handling only; not a full RTE certificate. No external prover, Eva, local libc model or project SDK required.', 'source_sha256':hashlib.sha256((HERE/'repro.c').read_bytes()).hexdigest(),'functions':results},indent=2)+'\n')
