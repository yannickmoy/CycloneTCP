"""Pure source-binding controls; not Frama-C proof results."""
from pathlib import Path
import hashlib,sys,tempfile,json
sys.path.insert(0,str(Path(__file__).parent/'upstream03'))
from active_models import resolve,reject_overrides

def main():
 results=[]
 with tempfile.TemporaryDirectory(prefix='change-state-model-controls-') as name:
  root=Path(name);p=root/'CycloneTCP/proof/frama-c/models/mock.h';p.parent.mkdir(parents=True);p.write_text('/*@ assigns \\nothing; */ void actualHelper(void);\n')
  e=dict(repository='CycloneTCP',source='proof/frama-c/models/mock.h',source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),contracts=[dict(function='actualHelper')])
  def call(active=(),flags=()):return resolve([e],active,[root],flags)[0]
  assert not call();reject_overrides(call(),{'actualHelper'});results.append('unconsumed model does not mask actual body')
  for active,flags,label in [([p],[],'active exact origin'),([],[f'-cpp-extra-args=-include {p}'],'explicit forced origin')]:
   assert call(active,flags)=={'actualHelper'}
   try:reject_overrides(call(active,flags),{'actualHelper'})
   except ValueError:results.append(label+' rejects actual-body override')
   else:raise AssertionError(label)
  assert not call([root/'unrelated/mock.h']);results.append('same basename cannot bind')
  p.write_text(p.read_text()+'/*changed*/\n')
  try:call([p])
  except ValueError:results.append('changed model hash rejected')
  else:raise AssertionError('hash')
  p.write_text('#line 1 "FRAMAC_SHARE/libc/mock.h"\nvoid actualHelper(void);\n');e['source_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
  assert call()=={'actualHelper'};results.append('virtual origin retained conservatively')
 print(json.dumps({'passed':len(results),'controls':results,'scope':'pure resolver controls; no installed model edits or proof execution'},indent=2))
if __name__=='__main__':main()
