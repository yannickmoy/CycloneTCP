"""Correct only the reuse adapter input spelling; actual Frama argv stays equals-form."""
from pathlib import Path
import argparse,json,hashlib,shutil,os
p=argparse.ArgumentParser();p.add_argument('--old',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rows=[];changed=0;arrays=0
for old in sorted(a.old.glob('*.json')):
 value=json.loads(old.read_text());new=a.out/old.name
 if isinstance(value,list):
  arrays+=1;out=[]
  for item in value:out.extend(['-eva-msg-key','-initial-state'] if item=='-eva-msg-key=-initial-state' else [item])
  if out!=value:
   assert value.count('-eva-msg-key=-initial-state')==1;changed+=1;new.write_text(json.dumps(out,indent=2)+'\n')
   rebuilt=[];i=0
   while i<len(out):
    if out[i]=='-eva-msg-key':assert out[i+1]=='-initial-state';rebuilt.append('-eva-msg-key=-initial-state');i+=2
    else:rebuilt.append(out[i]);i+=1
   assert rebuilt==value
  else:shutil.copy2(old,new)
 else:shutil.copy2(old,new)
 rows.append({'old':str(old),'old_sha256':h(old),'new':str(new),'new_sha256':h(new),'changed':h(old)!=h(new)})
assert arrays==42 and changed==24,(arrays,changed)
(a.out/'correction.json').write_text(json.dumps({'files':rows,'arrays':arrays,'changed_arrays':changed,'qualification':'Input JSON uses required split spelling. Unchanged replay-v6 checked_analysis converts it to the single equals-form actual Frama argument. No body/contract/helper/profile/model/selection/limit change; no completed analysis rerun.'},indent=2)+'\n');os.sync();print('Corrected arrays',changed,'of',arrays)
