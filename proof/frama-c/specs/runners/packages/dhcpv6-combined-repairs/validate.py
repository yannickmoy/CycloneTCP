"""Read-only validation of the closed combined repair matrix; no test reruns."""
from pathlib import Path
import argparse,json,hashlib,re

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();E=z.evidence.resolve();O=z.out.resolve();assert not O.exists();assert 'specs' not in O.parts;O.mkdir(parents=True)
 j=lambda p:json.loads(p.read_text());captures={};controls=[]
 for name in ('native-01','native-02','native-03','native-04'):
  D=E/name;status=j(D/'status.json');assert status['inputs_unchanged'] and status['runtime_unchanged'];before=j(D/'inputs-before.json');assert before==j(D/'inputs-after.json');assert j(D/'sdk-before.json')==j(D/'sdk-after.json');assert j(D/'models-before.json')==j(D/'models-after.json');cmds=j(D/'commands.json');assert len(cmds)==status['commands'];assert len({x['name'] for x in cmds})==len(cmds)
  for x in cmds:
   assert x==j(D/x['name']/'status.json');assert x['argv']==j(D/x['name']/'argv.json');assert x['matches'] and not x['timeout'];assert (x['exit']==0)==(x['expected']=='zero')
   if x['exit']!=0:
    log=D/x['name']/'command.log';text=log.read_text(errors='replace');diagnostic=next((line for line in text.splitlines() if 'runtime error:' in line or 'ERROR: AddressSanitizer' in line),'');first_frame=next((line for line in text.splitlines() if re.search(r'#0\s',line)),'')
    controls.append({'phase':name,'name':x['name'],'exit':x['exit'],'log_sha256':sha(log),'sanitizer_diagnostic':diagnostic,'first_frame':first_frame,'classification':'sanitizer input/lifetime boundary' if diagnostic else ('known strict whole-TU format failure' if x['name']=='status-whole-strict' else 'false oracle')})
  if name=='native-04':assert status['schedule_completed']
  else:assert not status['schedule_completed']
  captures[name]={'status':status,'input_count':len(before),'status_sha256':sha(D/'status.json'),'argv_count':len(cmds),'before_sha256':sha(D/'inputs-before.json'),'after_sha256':sha(D/'inputs-after.json')}
 expected={
 'native-03':{'relay-desired':'checks=145495','ia-regression-run':'checks=197171','ia-witness-run':'calls=1 offsets=116,','messages-regression-run':'checks=2002','duid-ethernet-run':'checks=107527'},
 'native-04':{'duid-nonethernet-run':'checks=107527','duid-nonethernet-vlan-off-run':'checks=107527','status-matrix':'cases=784 checks=9409','status-stream-error':'stream-error observed checks=5','status-positive':'positive OK','status-rejected':'rejected OK'}}
 positives=[]
 for phase,names in expected.items():
  for name,fragment in names.items():
   D=E/phase/name;assert j(D/'status.json')['exit']==0;assert fragment in (D/'command.log').read_text();positives.append({'phase':phase,'name':name,'expected_fragment':fragment,'log_sha256':sha(D/'command.log')})
 for fixture in ('witness','joint-witness'):
  for kind in ('advertise','reply','message-advertise','message-reply'):
   name='messages-'+fixture+'-'+kind;D=E/'native-03'/name;assert j(D/'status.json')['exit']==0;assert 'active=1 first=32/5 second=0/0' in (D/'command.log').read_text();positives.append({'phase':'native-03','name':name,'log_sha256':sha(D/'command.log')})
 ids=[]
 for name in ('native-03','native-04'):ids+=j(E/name/'preprocessed-identities.json')
 skips=[x for x in ids if x['matched'] is None];assert len(skips)==2 and all(x['function']=='nicGetLogicalInterface' and x['target_no_nic_call'] for x in skips)
 assert all(x['matched'] is True or x in skips for x in ids)
 mat=j(E/'assets-01/materialization.json');assert len(mat['definitions'])==100
 for row in mat['definitions']:assert row['body_tokens_match_after_hook_removal']
 strict=(E/'native-04/status-whole-strict/command.log').read_text();assert 'error:' in strict and 'format' in strict
 result={'reviewed':False,'accepted':False,'certified':False,'self_reviewed':True,'captures':captures,'successful_matrix_phases':['native-03 (completed groups only)','native-04'],'positive_observations':positives,'controls':controls,'preprocessed_identities':{'rows':len(ids),'exact_active':sum(x['active'] and x['matched'] is True for x in ids),'inactive':sum(not x['active'] and x['matched'] is True for x in ids),'explicit_unused_helper_omissions':skips},'source_definitions':100,'distinct_functions':len({x['function'] for x in mat['definitions']}),'failures':{'native-01':'Dependency-capture census omitted core/tcp config; no executable built or run.','native-02':'Reader treated GCC attribute as function; no executable built or run.','native-03':'Closed successful Relay/IA/message/Ethernet groups; reader rejected unused NIC helper omission before non-Ethernet build.'},'limitations':['Finite native observations only; no formal closure or remote-reachability claim.','Historical include/global layout retained; each actual target/helper definition re-extracted from guarded current main. Entry instrumentation only for four specified functions.','Abort-only excluded multicast/TCP/network/relay-task backends; real no-RTOS task creation does not execute dummy task.','Original Status whole-TU format mismatch retained; only exact direct Status target + real no-RTOS/endian helpers execute.','Arbitrary callback lifetime/reentrancy safety remains unproved; actual free-callback controls still fail as recorded.','Source/header/config, SDK/model and resolved compiler/runtime hashes are captured; this is not a whole-host/Python-module freeze.','No earlier proof or individual-repair certificate transferred.']}
 (O/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'result':str(O/'result.json'),'sha256':sha(O/'result.json'),'commands':sum(x['argv_count'] for x in captures.values()),'positive_observations':len(positives),'controls':len(controls),'body_rows':len(ids)}))
if __name__=='__main__':main()
