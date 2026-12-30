"""Validate deliberate append-only controller journals against recorded prefix hashes."""
from pathlib import Path
import hashlib,json

def journal_delta(A,folder,path,old_hash,J):
 p=Path(path);assert p in [A/'final-sequence-01/commands.json',A/'postprocessing-01/commands.json'];rows=J(p);plan=J(p.parent/'plan.json')['steps'];assert rows and len(rows)<=len(plan)
 for i,row in enumerate(rows):
  name,cmd=plan[i];assert row['name']==name and row['argv']==cmd
  if Path(cmd[2]).name=='record_reader.py':
   rec=Path(cmd[cmd.index('--out')+1]);st=J(rec/'status.json');expected=0 if st['exit']==0 and st['inputs_unchanged']and st['installed_paths_unchanged']else 1;assert row['exit']==expected
  else:
   assert Path(cmd[2]).name=='run_phase_final.py';phase=Path(cmd[cmd.index('--out')+1]);assert J(phase.with_name(phase.name+'-runtime')/'freeze.json')['unchanged'];assert row['exit']==J(phase.with_name(phase.name+'-runtime')/'status.json')['exit']==0
  if row['exit']!=0:assert i==len(rows)-1
 name=folder.name.removesuffix('-record');indices=[i for i,x in enumerate(rows)if x['name']==name];assert len(indices)==1;i=indices[0];prefix=(json.dumps(rows[:i],indent=2)+'\n').encode();assert hashlib.sha256(prefix).hexdigest()==old_hash
 cmd=rows[i]['argv'];inv=J(folder/'invocation.json')['argv'];assert [cmd[0],*cmd[2:]]==inv
 return {'prefix_entries':i,'current_entries':len(rows),'recorded_prefix_sha256':old_hash,'current_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'qualification':'Before/after record hashes are intact and equal. The current controller journal appends later completed steps; this does not relax any source/model/config hash. Prefix serialization is checked against the historical hash, not written back as historical evidence.'}
