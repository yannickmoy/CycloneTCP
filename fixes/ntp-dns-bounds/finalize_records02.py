#!/usr/bin/env python3
"""Bind closed native/tooling outputs to the applied production repair records."""
from pathlib import Path
import argparse,hashlib,json,re,os
p=argparse.ArgumentParser();p.add_argument('--raw-root',type=Path,required=True);a=p.parse_args();here=Path(__file__).resolve().parent;root=here.parents[1];raw=a.raw_root.resolve();sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
phases={'ntp-dns-bounds':('fixes-ntp-dns-bounds-final03',381,4),'mdns-name-conflicts':('fixes-mdns-name-conflicts-final03',1904,5),'udp-ip-link-allocation':('fixes-udp-ip-link-allocation-final01',5874,4),'dns-encoded-compare':('fixes-dns-encoded-compare-test01',2441738,0)}
summary={'status':'Production repairs applied and native regression checked; formal results remain historical. No commits.','reviewed':False,'accepted':False,'certified':False,'groups':{},'production_files':{}}
for group,(phase,expected,controls)in phases.items():
 d=root/'fixes'/group;out=raw/phase;before=json.loads((out/'inputs-before.json').read_text());after=json.loads((out/'inputs-after.json').read_text());assert before==after and json.loads((out/'freeze.json').read_text())['stable']
 for n,h in before.items():assert sha(n)==h,n
 logs={f.name:f.read_text(errors='replace')for f in out.glob('run-*.log')}
 if group=='ntp-dns-bounds':
  log=(out/'regression-after.log').read_text();assert 'CHECKS=381\n'in log;assert len(list(out.glob('control-before-*.log')))==controls
 elif group=='mdns-name-conflicts':
  count=sum(int(re.search(r'CHECKS=(\d+)',s)[1])for n,s in logs.items()if n.startswith('run-after'));assert count==expected,(group,count);assert len([n for n in logs if n.startswith('run-before')])==controls
 elif group=='udp-ip-link-allocation':
  count=sum(int(re.search(r'CHECKS=(\d+)',s)[1])for n,s in logs.items()if n.startswith('run-after')and n.endswith('-0.log'));assert count==expected;assert len([n for n in logs if n.startswith('run-before')])==controls;assert len([n for n in logs if n.endswith('-100.log')])==4
 else:
  comparison=json.loads((out/'comparison.json').read_text());assert comparison['after']['calls']==expected
 manifest={str(f):sha(f)for f in out.rglob('*')if f.is_file()};record={'status':'applied; native regression passed; not formally certified','native_checks':expected,'baseline_failure_controls':controls,'raw_directory':str(out),'raw_manifest':manifest,'command':['python3',str(d/'test.py'),'--out',str(out)],'source_hashes_at_validation':before,'limitations':'Actual-body finite ASan/UBSan and compiler diagnostics; not universal proof, SDK capture, network reachability or general alias/lifetime closure.','production_files_current':{n:sha(root/n)for n in json.loads((d/'source-hashes.json').read_text())},'uncommitted':True}
 if group=='dns-encoded-compare':record['baseline_diagnostic_calls']=2441738
 if group=='udp-ip-link-allocation':record['overflow_rejections']=1116;record['resource_children']=4
 if(d/'validation.json').exists():
  # The failed first assembly already wrote this exact completed record.
  assert json.loads((d/'validation.json').read_text())==record
 else:
  (d/'validation.json').write_text(json.dumps(record,indent=2)+'\n')
 summary['groups'][group]={'record':str(d/'README.md'),'record_sha256':sha(d/'README.md'),'patch':str(d/'changes.patch'),'patch_sha256':sha(d/'changes.patch'),'validation':str(d/'validation.json'),'validation_sha256':sha(d/'validation.json'),'native_checks':expected,'baseline_failure_controls':controls,'raw_files':len(manifest)};summary['production_files'].update(record['production_files_current'])
policy=raw/'fixes-sntp-lane-policy02';pr=json.loads((policy/'results.json').read_text())
for n,count in [('policy',31),('features',15)]:
 assert pr[n]['stable']and pr[n]['returncode']==0 and pr[n]['observed_count']==[str(count)]and pr[n]['ok']
 # Other authorized agents may change shared tooling after this closed test.
 # Preserve its original stable capture and identify current-version differences.

tool_changes={f:{'at_test':h,'current':sha(f)}for entry in pr.values()for f,h in entry['inputs_after'].items()if sha(f)!=h}
summary['tooling_tests']={'current_tool_changes_after_closed_tests':tool_changes,'policy':31,'features':15,'result':str(policy/'results.json'),'sha256':sha(policy/'results.json'),'scope':'Scoped contemporaneous source/tool captures; not exhaustive test/SDK/runtime inputs.'}
summary['raw_preservation']='Original snapshots and failed/preliminary outputs remain separate; no historical proof/native count is transferred to repaired code.'
path=here/'LANE_REPAIR_SUMMARY.json';assert not path.exists();path.write_text(json.dumps(summary,indent=2)+'\n')
for group in phases:
 for f in (root/'fixes'/group).rglob('*'):
  if f.is_file():
   with f.open('rb')as stream:os.fsync(stream.fileno())
print(json.dumps({'summary':str(path),'sha256':sha(path),'production_files':summary['production_files'],'groups':summary['groups']},indent=2))
