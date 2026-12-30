"""Actual frontend macro/consumed-header measurement; no program execution."""
from pathlib import Path
import argparse,hashlib,json,shlex,subprocess,os

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
 with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--native-command',type=Path,required=True);p.add_argument('--before',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir();old=shlex.split(a.native_command.read_text());assert old[-2:]==['-fsyntax-only','dns_sd/dns_sd_responder.c'];prefix=old[:-2];rows=[{'name':n,'argv':prefix+f+['dns_sd/dns_sd_responder.c'],'cwd':str(a.root)}for n,f in [('headers-before',['-M','-MT','profile']),('macros',['-dM','-E']),('headers-after',['-M','-MT','profile'])]];save(a.out/'schedule.json',rows);before=json.loads(a.before.read_text());deps={};statuses=[]
for row in rows:
 log=a.out/(row['name']+'.log')
 with log.open('xb')as f:r=subprocess.run(row['argv'],cwd=a.root,stdout=f,stderr=subprocess.STDOUT,timeout=90)
 status={'returncode':r.returncode,'log_sha256':h(log),'argv':row['argv'],'cwd':row['cwd']};save(a.out/(row['name']+'.json'),status);statuses.append(status);assert r.returncode==0
 if row['name'].startswith('headers'):
  current={str((a.root/x).resolve()):h((a.root/x).resolve())for x in shlex.split(log.read_text().replace('\\\n',' ').split(':',1)[1])}
  for x,digest in current.items():assert before[x]==digest
  if deps:assert current==deps
  else:deps=current
macros={}
for line in (a.out/'macros.log').read_text().splitlines():
 parts=line.split(maxsplit=2)
 if len(parts)>=2 and parts[0]=='#define':macros[parts[1]]=parts[2]if len(parts)==3 else ''
selected={k:macros.get(k)for k in ['DNS_SD_SUPPORT','MDNS_RESPONDER_SUPPORT','IPV4_SUPPORT','IPV6_SUPPORT','DNS_SD_MAX_INSTANCE_NAME_LEN','DNS_SD_MAX_SERVICE_NAME_LEN','DNS_SD_MAX_METADATA_LEN','USE_NO_RTOS','DNS_SD_TRACE_LEVEL','MDNS_TRACE_LEVEL','DNS_TRACE_LEVEL','ENABLED','DISABLED','__SIZEOF_SIZE_T__','__SIZEOF_INT__']};assert [selected[k]for k in ['DNS_SD_MAX_INSTANCE_NAME_LEN','DNS_SD_MAX_SERVICE_NAME_LEN','DNS_SD_MAX_METADATA_LEN']]==['32','32','128'];assert 'USE_NO_RTOS'in macros
save(a.out/'result.json',{'native_command':str(a.native_command),'native_command_sha256':h(a.native_command),'macros':selected,'actual_headers':deps,'statuses':statuses,'scope':'Actual native frontend expansion and consumed-header before/after binding; absent trace macros stay absent, not explicit zero. Frama frontend separately checked during materialization.'})
