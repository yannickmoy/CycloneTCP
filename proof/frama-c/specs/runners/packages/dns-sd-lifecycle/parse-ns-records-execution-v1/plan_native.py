"""Prepare native execution map from the closed compiler preparation; no C execution."""
from pathlib import Path
import argparse,hashlib,json,subprocess

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);a=p.parse_args();E=a.evidence.resolve()
 old=json.loads((E/'NATIVE_PREPARATION_MAP01.json').read_text());inner=old['inner_argv'][:];inner.remove('--prepare-only');inner[inner.index('--out')+1]=str(E/'native01')
 inner+=['--header-manifest',str(E/'native-prepared01/headers.json'),'--warning-manifest',str(E/'native-prepared01/warning-policy.json'),'--runtime-before',str(E/'native-full01/inputs-before.json')]
 producer=inner+['--plan-only'];r=subprocess.run(producer,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=False);assert r.returncode==0,r.stderr.decode();plan=json.loads(r.stdout);assert len(plan)==318
 save(E/'NATIVE_PLAN01.json',plan)
 outer=old['argv'][:old['argv'].index('--')];outer[outer.index('--out')+1]=str(E/'native-full01')
 outer=[x.replace('NATIVE_PREPARATION_MAP01.json','NATIVE_MAP01.json').replace('NATIVE_PREPARATION_PLAN01.json','NATIVE_PLAN01.json') for x in outer]
 outer+=['--input-root',str(E/'native-prepared01'),'--input-root',str(Path(__file__).resolve().parent),'--',*inner]
 pins={k:v for k,v in old['pins'].items() if not k.endswith('NATIVE_PREPARATION_PLAN01.json')}
 for path in [Path(__file__).resolve(),E/'NATIVE_PREPARATION_MAP01.json',E/'native-prepared01/headers.json',E/'native-prepared01/warning-policy.json',E/'NATIVE_PLAN01.json',E/'native-preprocess-audit01.json']:
  pins[str(path)]=h(path)
 for k,v in pins.items():assert h(k)==v,k
 save(E/'NATIVE_MAP01.json',{'argv':outer,'inner_argv':inner,'pins':pins,'plan_producer':{'argv':producer,'returncode':r.returncode,'stderr':r.stderr.decode()},'scope':'318 native commands after closed formal capture. Four predicted 677-case positive programs and 26 controls; predictions until actual output. Actual92 before/after header sets and binary runtime dependency coverage required. No formal re-execution.'})
 print(json.dumps({'map_sha256':h(E/'NATIVE_MAP01.json'),'plan_sha256':h(E/'NATIVE_PLAN01.json'),'commands':len(plan)}))
if __name__=='__main__':main()
