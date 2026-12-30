"""Fresh source/patch reconciliation and policy checks; no analyzer replay."""
from pathlib import Path
import argparse,json,hashlib,subprocess,sys,shutil,time
p=argparse.ArgumentParser();p.add_argument('--root',required=True,type=Path);p.add_argument('--validation',required=True,type=Path);p.add_argument('--main',required=True,type=Path);p.add_argument('--out',required=True,type=Path);z=p.parse_args();R=Path.cwd();A=z.root.resolve();V=z.validation.resolve();M=z.main.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();J=lambda p:json.loads(p.read_text());assert J(V/'status.json')['inputs_unchanged'];C=A/'combined-retry-01';assert H(M/'tftp/tftp_client.c')==H(C/'forward/tftp/tftp_client.c');source={};records=[]
# Direct selected C/H provenance is checked against current main. Source views
# retain private annotations and are not claimed to be a canonical main proof.
for slug in ['open','io']:
 d=J(C/(slug+'-assets')/'source-lineage.json')
 for rel,rec in d['files'].items():
  old=Path(rec['path']);new=(M.parent if rel.startswith('Common/')else M)/rel
  assert H(old)==rec['sha256'];source[rel]={'snapshot_path':str(old),'snapshot_sha256':H(old),'main_path':str(new),'main_sha256':H(new),'same_bytes':old.read_bytes()==new.read_bytes(),'qualification':'Intentional combined repair'if rel=='tftp/tftp_client.c'else'Unchanged helper/header input'if old.read_bytes()==new.read_bytes()else'Historical source difference; no current-main proof transfer'}
before={str(Path(x['main_path'])):x['main_sha256']for x in source.values()};before.update({str(R/'fixes/tftp-read-file-counter-alias/repair.patch'):H(R/'fixes/tftp-read-file-counter-alias/repair.patch'),str(C/'open-file-retry.patch'):H(C/'open-file-retry.patch')})
def run(n,cmd):
 start=time.time()
 with(O/(n+'.log')).open('w')as f:q=subprocess.run(cmd,cwd=R,stdout=f,stderr=subprocess.STDOUT)
 rec={'name':n,'argv':cmd,'exit':q.returncode,'seconds':time.time()-start};records.append(rec);(O/'commands.json').write_text(json.dumps(records,indent=2)+'\n');assert q.returncode==0,n
patches=[C/'open-file-retry.patch',R/'fixes/tftp-read-file-counter-alias/repair.patch']
for tag,order in [('forward',patches),('reverse',patches[::-1])]:
 d=O/tag;(d/'tftp').mkdir(parents=True);shutil.copy2(R/'tftp/tftp_client.c',d/'tftp/tftp_client.c')
 for i,f in enumerate(order):run(tag+'-'+str(i),['patch','--batch','--fuzz=0','-p1','-d',str(d),'-i',str(f)])
 assert H(d/'tftp/tftp_client.c')==H(C/'forward/tftp/tftp_client.c')
sys.path.insert(0,str(R/'proof/frama-c/codebase'));import verify_response_body as v
policy={str(f.resolve()):H(f)for f in(R/'proof/frama-c').rglob('*')if f.is_file()and f.suffix.lower()in{'.json','.yaml','.yml','.toml','.conf'}and not any(x.startswith('out-')or x in{'.git','__pycache__','.frama-c'}for x in f.relative_to(R/'proof/frama-c').parts)};testbefore=v.inputs(set(map(Path,policy)));(O/'test-inputs-before.json').write_text(json.dumps(testbefore,indent=2)+'\n')
for n,folder,pattern,count in [('policy','proof/frama-c','test_proof_policy.py',31),('features','proof/frama-c/codebase','test_features.py',15)]:
 run(n,[sys.executable,'-B','-m','unittest','discover','-s',folder,'-p',pattern]);assert f'Ran {count} tests'in(O/(n+'.log')).read_text()
aftertest=v.inputs(set(map(Path,policy)));(O/'test-inputs-after.json').write_text(json.dumps(aftertest,indent=2)+'\n');assert testbefore==aftertest;after={f:H(Path(f))for f in before};assert before==after
for n,d in [('source-comparison.json',source),('inputs-before.json',before),('inputs-after.json',after)]: (O/n).write_text(json.dumps(d,indent=2)+'\n')
(O/'summary.json').write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'main_combined_source_sha256':H(M/'tftp/tftp_client.c'),'source_comparison':source,'commute':True,'tests':{'policy':31,'features':15},'inputs_unchanged':True,'test_inputs_unchanged':True,'validation_sha256':H(V/'summary.json')},indent=2)+'\n');print('Combined patch application and 31+15 policy/feature checks passed; no proof acceptance.')
