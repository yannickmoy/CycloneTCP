"""Read-only preparation chronology, bound to actual closed logs/captures."""
from pathlib import Path
import argparse,hashlib,json

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();E=a.evidence;assert not a.out.exists()
 checks=[('preparation-full01',1,'preparation-full01/command.log','j=1;','Successful GCC/reference parse retained; reader failed to recognize normalized uint_t cast.'),('preparation-full02',1,'preparation-full02/command.log','normalized[name]==body_tokens','Only missing bare/imported parses ran successfully; reader then rejected second importer-added loop compound.'),('preparation-full03',0,None,None,'Read-only exact two declaration-free loop-scope normalization,10 recognizer controls and763 merged interfaces; no parser rerun.'),('formal-preparation-full01',1,'formal-prepared01/0.log',"error_t",'Copied canonical signature regex rejected void before any fixture compiler/parser command.'),('formal-preparation-full02',1,'formal-prepared02/parse/parse/proof.log','flexible','Canonical audit, publication, actual-M and GCC strict passed; Frama rejected embedded non-final flexible-array UdpHeader.'),('formal-preparation-full03',1,'formal-prepared03/1.log','read-only','Byte-backed formal fixture passed actual-M; GCC strict rejected initialization through const receive pointer. Frama not executed.'),('formal-preparation-full04',0,None,None,'Owned writable byte-buffer initialization corrected; actual-M/strict/Frama zero-goal succeeded. Target/helper clauses and executable production bodies unchanged.'),('native-preparation-full01',0,None,None,'380 GCC actual-M/strict/preprocessing commands completed with12 exact inherited sign-compare original failures and narrow matched warning policies; no native link/program.'),('native-preprocess-audit-full01',0,None,None,'Read-only92dependencysets/46preprocessingpairs audited; no program execution.')]
 records=[]
 for name,rc,log,token,narrative in checks:
  d=E/name;before=json.loads((d/'inputs-before.json').read_text());assert before==json.loads((d/'inputs-after.json').read_text());freeze=json.loads((d/'freeze.json').read_text());status=json.loads((d/'status.json').read_text());assert freeze['unchanged']is True and status['exit']==rc
  row={'capture':str(d),'returncode':rc,'count':len(before),'before_sha256':h(d/'inputs-before.json'),'after_sha256':h(d/'inputs-after.json'),'scope':narrative}
  if log:
   p=E/log;assert token.lower()in p.read_text(errors='replace').lower();row.update(log=str(p),log_sha256=h(p),matched_token=token)
  records.append(row)
 result={'records':records,'unexecuted_maps':['FORMAL_MAP01.json','NATIVE_MAP01.json'],'scope':'Preparation reader/fixture corrections only; no substantive body/helper/domain refinement. Each successful command is reused only with exact evidence in its continuation. The final formal byte-backed UDP fixture and native GNU embedded FAM layout are distinct ABI contexts. Earlier failures and zero-goal diagnostics are not proof results.'}
 with a.out.open('x')as f:json.dump(result,f,indent=2);f.write('\n')
if __name__=='__main__':main()
