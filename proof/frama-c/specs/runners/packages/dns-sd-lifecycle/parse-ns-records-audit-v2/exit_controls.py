"""Read-only positive/negative controls for void target-end evidence recognizer."""
import argparse,json
from pathlib import Path
from validate import recognized_target_exit
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists()
cases=[('null-context',['  context ∈ {0}'],True),('empty-loop',['  i ∈ {0}','  context ∈ {{ &c }}'],True),('nontermination',['NON TERMINATING FUNCTION','  context ∈ {0}'],False),('unknown-format',['unrecognized'],False),('bottom',['  context ∈ ⊥'],False),('entry-local-only',['  unrelated ∈ {1}'],False),('no-block',None,False)]
rows=[]
for name,lines,want in cases:
 got=bool(recognized_target_exit([{'lines':lines}] if lines is not None else []));assert got is want;rows.append({'name':name,'lines':lines,'recognized':got,'expected':want})
a.out.write_text(json.dumps({'controls':rows,'scope':'Recognizer controls only; own-target block selection/source-local binding and helper-cut checks remain in full validator. No analysis or reachability inferred from synthetic text.'},indent=2)+'\n')
