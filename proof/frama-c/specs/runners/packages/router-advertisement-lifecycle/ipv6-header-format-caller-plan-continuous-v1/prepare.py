"""Select the source-confirmed direct consumer before any substantive execution."""
from pathlib import Path
import argparse,json,hashlib,shutil,os
p=argparse.ArgumentParser();p.add_argument('--old',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();rows=[]
for src in sorted(a.old.glob('*.json')):
 name=src.name;value=json.loads(src.read_text());dest=a.out/name
 if name=='callers-ordinary-ipv6SendDatagram.json':
  assert value.count('ipv6SendDatagram')==2,value
  value=[x.replace('ipv6SendDatagram','ipv6SendPacket') for x in value];dest=a.out/'callers-ordinary-ipv6SendPacket.json';dest.write_text(json.dumps(value,indent=2)+'\n')
 elif name=='schedule.json':
  row=value['phases']['callers'][-1];assert row=={'name':'ordinary-ipv6SendDatagram','analysis':'callers-ordinary-ipv6SendDatagram.json'}
  row.update(name='ordinary-ipv6SendPacket',analysis='callers-ordinary-ipv6SendPacket.json');dest.write_text(json.dumps(value,indent=2)+'\n')
 else:shutil.copy2(src,dest)
 rows.append({'old':str(src),'old_sha256':h(src),'new':str(dest),'new_sha256':h(dest),'changed':h(src)!=h(dest)})
assert sum(x['changed'] for x in rows)==2
(a.out/'direct-caller-correction.json').write_text(json.dumps({'files':rows,'qualification':'Before substantive analysis, replace only indirect SendDatagram diagnostic with direct SendPacket consumer. Two selectors (wp-fct/rte-initialized), row/name and filename change; no source/contract/helper/profile/model/limit change. Earlier preparation labels retained as history.'},indent=2)+'\n');os.sync();print('Direct caller selection prepared')
