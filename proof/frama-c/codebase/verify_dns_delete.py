"""Check DNS entry deletion with the actual UDP callback-removal body and branch-sensitive contracts."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='dnsDeleteEntry';view=w/'view';view.mkdir()
udp=(r/'core/udp.c').read_text();i=udp.index('error_t udpUnregisterRxCallback(');start=udp.rfind('/*@',0,i);helper=udp[start:i];requirements=re.findall(r'   requires (.*);',helper);assert len(requirements)==7
swap=lambda s:re.sub(r'(?<!->)(?<!\.)\b(interface|port)\b',lambda m:'(entry->'+m[0]+')',s)
called=r'entry!=\null && entry->state==DNS_STATE_IN_PROGRESS && entry->port!=0'
active=called+r' && entry->interface!=\null'
frame=next(line.strip() for line in helper.splitlines() if line.strip().startswith('assigns {'))
spec=r'''/*@
 requires entry!=\null ==> \valid(&entry->state);
 requires entry!=\null ==> \initialized(&entry->state);
 requires entry!=\null ==> \valid(&entry->refCount);
 requires entry!=\null && entry->state==DNS_STATE_IN_PROGRESS ==> \valid_read(&entry->port);
 requires entry!=\null && entry->state==DNS_STATE_IN_PROGRESS ==> \initialized(&entry->port);
'''+f' requires {called} ==> \\valid_read(&entry->interface);\n requires {called} ==> \\initialized(&entry->interface);\n requires {called} ==> (entry->interface==\\null || \\object_pointer(entry->interface));\n'+''.join(' requires '+called+' ==> ('+swap(x)+');\n' for x in requirements)+r''' terminates \true;
 exits \false;
 ensures entry!=\null ==> entry->state==DNS_STATE_NONE && entry->refCount==0;
 ensures entry!=\null ==> \initialized(&entry->state) && \initialized(&entry->refCount);
 behavior null_entry:
  assumes entry==\null;
  assigns \nothing;
 behavior passive:
  assumes entry!=\null && (entry->state!=DNS_STATE_IN_PROGRESS || entry->port==0 || entry->interface==\null);
  assigns entry->state,entry->refCount \from indirect:entry;
 behavior active:
  assumes '''+active+r''';
  assigns entry->state,entry->refCount \from indirect:entry;
  '''+swap(frame)+r'''
 complete behaviors;
 disjoint behaviors;
*/'''
def replace(s,new):
 i=s.index('void dnsDeleteEntry(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2
 if s[end:i].strip():
  assert 'Detailed contract: dns/dns_cache.c.' in s[end:i] and 'Full definition contract' in new;return s
 return s[:start]+new+'\n'+s[i:]
files=['core/net.h','dns/dns_client.h','dns/dns_cache.h','dns/dns_cache.c','core/udp.c'];mapping={file:view/pathlib.Path(file).name for file in files}
for file in files:
 old=(r/file).read_text();s=old
 if not args.baseline and file.startswith('dns/dns_cache.'):
  s=replace(s,spec if file.endswith('.c') else '/* Full definition contract follows complete NetContext in the analysis unit. */')
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for original,new in mapping.items():s=s.replace('#include "'+original+'"',f'#include "{new}"')
 mapping[file].write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P']
for file in ['dns/dns_cache.c','core/udp.c']:
 native[-1]=file;old=subprocess.check_output(native,cwd=r);native[-1]=str(mapping[file]);new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/(pathlib.Path(file).name+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';entry.write_text(f'''#include "{view/'dns_cache.c'}"
#include <__fc_builtin.h>
#include <stdint.h>
static unsigned invoked;
static void callback(NetInterface *i,const IpPseudoHeader *p,const UdpHeader *h,const NetBuffer *b,size_t o,const NetRxAncillary *a,void *v){{invoked++;}}
void proofEvaGeneratedEntry(void) {{
 NetContext ctx;NetInterface iface;DnsCacheEntry e;
 dnsDeleteEntry(NULL);
 e.state=DNS_STATE_NONE;dnsDeleteEntry(&e);
 /*@ assert passive: e.state==DNS_STATE_NONE && e.refCount==0 && !\\initialized(&e.port) && !\\initialized(&e.interface); */
 e.state=(DnsState)Frama_C_interval(2,INT32_MAX);dnsDeleteEntry(&e);
 /*@ assert arbitrary_passive: e.state==DNS_STATE_NONE && e.refCount==0; */
 e.state=DNS_STATE_IN_PROGRESS;e.port=0;dnsDeleteEntry(&e);
 /*@ assert zero_port: e.state==DNS_STATE_NONE && e.refCount==0 && !\\initialized(&e.interface); */
 e.state=DNS_STATE_IN_PROGRESS;e.port=55;e.interface=NULL;dnsDeleteEntry(&e);
 /*@ assert null_interface: e.state==DNS_STATE_NONE && e.refCount==0; */
 for(unsigned k=0;k<UDP_CALLBACK_TABLE_SIZE;k++)ctx.udpCallbackTable[k].callback=NULL;
 iface.netContext=&ctx;e.state=DNS_STATE_IN_PROGRESS;e.interface=&iface;dnsDeleteEntry(&e);
 /*@ assert empty: e.state==DNS_STATE_NONE && e.refCount==0 && !\\initialized(&ctx.udpCallbackTable[0].port); */
 ctx.udpCallbackTable[0].callback=callback;ctx.udpCallbackTable[0].port=55;ctx.udpCallbackTable[0].interface=&iface;
 ctx.udpCallbackTable[UDP_CALLBACK_TABLE_SIZE-1].callback=callback;ctx.udpCallbackTable[UDP_CALLBACK_TABLE_SIZE-1].port=55;ctx.udpCallbackTable[UDP_CALLBACK_TABLE_SIZE-1].interface=&iface;
 ctx.dnsCache[0].state=DNS_STATE_IN_PROGRESS;ctx.dnsCache[0].port=55;ctx.dnsCache[0].interface=&iface;dnsDeleteEntry(&ctx.dnsCache[0]);
 /*@ assert duplicate: ctx.dnsCache[0].state==DNS_STATE_NONE && ctx.dnsCache[0].refCount==0 && ctx.udpCallbackTable[0].callback==\\null && ctx.udpCallbackTable[UDP_CALLBACK_TABLE_SIZE-1].callback==\\null && invoked==0; */
 static const NetContext readonly_context={{0}};iface.netContext=(NetContext *)&readonly_context;e.state=DNS_STATE_IN_PROGRESS;dnsDeleteEntry(&e);
 /*@ assert readonly_empty: e.state==DNS_STATE_NONE && e.refCount==0; */
 /*@ assert deliberately_false: e.refCount==17; */
}}
''')
src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(view/'dns_cache.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a[a.index('-then'):a.index('-then')]=[str(view/'udp.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];ev[ev.index('-main'):ev.index('-main')]=[str(view/'udp.c')]
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn+',udpUnregisterRxCallback'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
extra={src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if not args.baseline:
  h=list(a);h[h.index('-wp-fct')+1]='udpUnregisterRxCallback';h[h.index('-rte-initialized')+1]='udpUnregisterRxCallback';h[h.index('-wp-report-json')+1]=str(w/'helper/report.json');h[h.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',h))
  c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',udpUnregisterRxCallback,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode in ['eva','combined'] and (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'udpUnregisterRxCallback','proofEvaGeneratedEntry']];v.write_json(w/mode/'result.json',{'checks':rs});print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if mode!='eva' and (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
