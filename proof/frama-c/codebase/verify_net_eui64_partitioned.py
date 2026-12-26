"""Replay separate EUI-64 setter callers with actual no-RTOS helpers; retain model qualification."""
import argparse,pathlib,json,shlex,sys,csv,collections,re,concurrent.futures,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetEui64';profile=target.parent;src=target/'eva/netSetEui64/command.txt';wp=target/'command.txt';generated=target/'eva/netSetEui64/entry.c';original=b/'contexts/net_eui64_netSetEui64.c';old=w/'template'
fingerprint=json.load((run/'run-inputs.json').open())['fingerprint'];assert all(v.digest(r/x)==fingerprint['sha256'][x] for x in ['core/net.c','core/net.h'])
base=shlex.split(src.read_text());base[base.index(str(generated))]=str(original);base[base.index('-eva-precision')+2:base.index('-eva-precision')+2]=['-eva-ilevel','256'];base[base.index('-report-csv')+1]=str(old/'eva-properties.csv');base[base.index('-save')+1]=str(old/'eva.sav')
selected='netSetEui64,netLock,netUnlock,osAcquireMutex,osReleaseMutex'
for flag in ['-rte-select','-rte-initialized']:base[base.index(flag)+1]=selected
index=base.index('-eva');base[index:index]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=shlex.split(wp.read_text());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]=selected+',proofEvaGeneratedEntry';c[c.index('-wp-prover')+1]='alt-ergo,z3,cvc5';c[c.index('-wp-script')+1]='init';index=c.index('-wp-strategy');del c[index:index+2];c[c.index('-wp-timeout')+1]='2';c[c.index('-wp-report-json')+1]=str(old/'report.json');c[c.index('-wp-session')+1]=str(old/'session');c+=['-then','-report','-report-csv',str(old/'properties.csv')];base+=['-then']+c;jobs=[]
for mode in ['invalid','copy','self','readonly']:
 d=w/mode;d.mkdir();entry=d/'entry.c';lines=['#include "core/net.c"','#include <__fc_builtin.h>','#include <stdint.h>','_Static_assert(sizeof(Eui64)==8,"Reviewed EUI-64 layout");','void proofEvaGeneratedEntry(void) {',' NetContext context;NetInterface iface,unused,other;Eui64 source,unwritten;error_t e;']
 if mode=='invalid':lines+=[' e=netSetEui64(NULL,&unwritten);',' /*@ assert null_interface: e==ERROR_INVALID_PARAMETER && !\\initialized(&unwritten.b[0]); */',' e=netSetEui64(&unused,NULL);',' /*@ assert null_source: e==ERROR_INVALID_PARAMETER && !\\initialized(&unused.netContext); */',' e=netSetEui64(&unused+1,NULL);',' /*@ assert unused_one_past: e==ERROR_INVALID_PARAMETER; */']
 else:
  lines+=[' iface.netContext=&context;iface.id=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);',' uint32_t marker=iface.id;unsigned k;',r''' /*@ loop invariant 0<=k<=8;
     loop invariant \initialized(source.b+(0..k-1));
     loop assigns k,source.b[0..7],Frama_C_entropy_source;
     loop variant 8-k;
 */''',' for(k=0;k<8;k++)source.b[k]=(uint8_t)Frama_C_interval(0,255);']
  if mode=='self':lines+=[' iface.eui64=source;',' e=netSetEui64(&iface,&iface.eui64);']
  elif mode=='readonly':lines+=[' static const NetContext readonly_context;',' iface.netContext=(NetContext *)&readonly_context;other.eui64=source;',' e=netSetEui64(&iface,&other.eui64);']
  else:lines+=[' e=netSetEui64(&iface,&source);']
  lines+=[' /*@ assert status: e==NO_ERROR; */',' /*@ assert initialized: \\initialized(&iface.eui64); */',' /*@ assert bytes: \\forall integer k;0<=k<8 ==> iface.eui64.b[k]==source.b[k]; */',' /*@ assert id_frame: iface.id==marker; */']
  if mode=='readonly':lines+=[' /*@ assert context_frame: iface.netContext==&readonly_context; */',' /*@ assert other_unwritten: !\\initialized(&other.netContext); */']
  else:lines+=[' /*@ assert context_frame: iface.netContext==&context; */',' /*@ assert mutex_unwritten: !\\initialized(&context.mutex); */']
 lines+=['}'];entry.write_text('\n'.join(lines)+'\n');a=[x.replace(str(old),str(d)) for x in base];a[a.index(str(original))]=str(entry);jobs.append((mode,d,entry,a))
def task(job):
 mode,d,entry,a=job;extra={src,wp,generated,original,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h'}|set((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'report.json').exists():
  g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in ['netSetEui64','netLock','netUnlock','osAcquireMutex','osReleaseMutex','proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
  return all(x['passed'] for x in g) and bool(rs) and all(x['status'] in ['Valid','Dead'] for x in rs)
 else:print(mode,status,flush=True);return False
with concurrent.futures.ThreadPoolExecutor(2) as pool:passed=list(pool.map(task,jobs))
v.write_json(w/'summary.json',{'all_stated_context_checks_passed':all(passed),'accepted_independent':False,'qualification':'Typed union warnings and independent aggregate-initialization gap remain; these are finite constructed entry contexts.'})
if not all(passed):raise SystemExit(1)
