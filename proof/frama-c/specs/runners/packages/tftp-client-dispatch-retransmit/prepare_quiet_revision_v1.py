"""One mapped annotation-only quiet-length revision; no input requirement change."""
from pathlib import Path
import argparse,json,hashlib,shutil,difflib,ast
p=argparse.ArgumentParser();p.add_argument('--contracts',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();C=z.contracts.resolve();P=z.tools.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();files={}
for f in sorted(C.glob('*.acsl.in')):
 old=f.read_text();new=old
 if f.name=='tftpClientProcessPacket.acsl.in':
  for behavior in ['short_packet','ignored_opcode']:
   start=new.index(' behavior '+behavior+':');end=new.find(' behavior ',start+1)
   if end<0:end=len(new)
   text=new[start:end];assert text.count('  assigns \\nothing;')==1
   extra='''  ensures length_preserved: context->inPacketLen == \\old(context->inPacketLen);
  ensures length_storage: \\valid_read(&context->inPacketLen);
  ensures length_initialized: \\initialized(&context->inPacketLen);
'''
   text=text.replace('  assigns \\nothing;\n','  assigns \\nothing;\n'+extra);new=new[:start]+text+new[end:]
  assert [l for l in old.splitlines()if l.lstrip().startswith('requires ')]==[l for l in new.splitlines()if l.lstrip().startswith('requires ')]
 (O/f.name).write_text(new);files[f.name]={'before':H(f),'after':H(O/f.name),'changed':old!=new,'diff':''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='v1/'+f.name,tofile='v2/'+f.name))}
assert sum(x['changed']for x in files.values())==1
(O/'revision.json').write_text(json.dumps({'files':files,'requires_unchanged':True,'new_postconditions':6,'body_annotations_added':0,'helper_contracts_unchanged':True,'scope':'Quiet matched short/ignored behaviors already read initialized length; no new entry restriction. New guarantees are obligations, not assumed body facts.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
s=(P/'run_imported.py').read_text();old="  if z.phase=='assess-wp':\n   for f in F:wp(f+'-modular',f,fixture='callers.c')";assert s.count(old)==1;s=s.replace(old,old+"\n  else:\n   for f in F:\n    if f.startswith('proofPacket'):wp(f+'-modular',f,fixture='callers.c')");ast.parse(s);out=P/'run_imported_final.py';assert not out.exists();out.write_text(s)
s=(P/'run_phase_v4.py').read_text();s=s.replace("else 'run_imported.py'","else 'run_imported_final.py'").replace("['run_imported.py','run_imported_v3.py']","['run_imported.py','run_imported_v3.py','run_imported_final.py']");ast.parse(s);out=P/'run_phase_final.py';assert not out.exists();out.write_text(s)
print(json.dumps({'contracts':str(O),'postconditions':6,'helper_changes':0,'requires_changes':0,'final_modular_callers':7}))
