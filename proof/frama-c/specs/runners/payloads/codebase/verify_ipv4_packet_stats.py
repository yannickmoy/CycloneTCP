"""Replay existing IPv4 packet-counter contracts with concrete callers and actual broadcast classification."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--side',choices=['in','out'],required=True);p.add_argument('--implementation',choices=['modular','inlined'],default='inlined');p.add_argument('--context',choices=['full','target'],default='full');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'ipv4').mkdir(parents=True);side=args.side;fn='ipv4Update'+side.title()+'Stats';profile=run/'ipv4__ipv4_misc.c';target=profile/fn;helper='ipv4IsBroadcastAddr'
for name in ['ipv4/ipv4_misc.c','ipv4/ipv4_misc.h']:
 old=(r/name).read_text();s=old
 if name.endswith('.c') and args.implementation=='inlined':
  i=s.index('bool_t '+helper+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "ipv4/ipv4_misc.h"','#include "'+str(view/'ipv4/ipv4_misc.h')+'"');(view/name).write_text(s)
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='ipv4/ipv4_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'ipv4/ipv4_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define IPV4_STATS_SUPPORT ENABLED' in macros and '#define IPV4_ADDR_LIST_SIZE 1' in macros
fields=[side+'BcastPkts',side+'McastPkts',side+'McastOctets']+(['outTransmits','outOctets'] if side=='out' else []);body=''
cases=[('global','IPV4_BROADCAST_ADDR','0','0','0',True,False),('multicast','IPV4_ADDR(224,0,0,1)','0','0','0',False,True),('unicast','IPV4_ADDR(172,16,0,1)','0','0','0',False,False),('directed','IPV4_ADDR(10,255,0,255)','4294967295U','IPV4_ADDR(10,0,0,1)','IPV4_ADDR(255,0,255,0)',True,False),('hostmask','IPV4_ADDR(10,0,0,1)','IPV4_ADDR_STATE_TENTATIVE','IPV4_ADDR(10,0,0,1)','IPV4_BROADCAST_ADDR',False,False)]
for name,address,state,host,mask,bc,mc in cases:
 body+='{NetInterface interface={0};NetContext context={0};interface.netContext=&context;\ninterface.ipv4Context.addrList[0].state=(Ipv4AddrState)'+state+';interface.ipv4Context.addrList[0].addr='+host+';interface.ipv4Context.addrList[0].subnetMask='+mask+';\n'
 for f in fields:body+='interface.ipv4IfStats.'+f+'=18446744073709551615ULL;context.ipv4SystemStats.'+f+'=17;\n'
 body+=fn+'(&interface,'+address+',18446744073709551615ULL);\n'
 for f in fields:
  change=bc if f==side+'BcastPkts' else mc if f in [side+'McastPkts',side+'McastOctets'] else True;octets=f.endswith('Octets');local='18446744073709551614ULL' if octets else '0';system='16' if octets else '18'
  if not change:local='18446744073709551615ULL';system='17'
  body+='/*@ assert '+name+'_'+f+': interface.ipv4IfStats.'+f+'=='+local+' && context.ipv4SystemStats.'+f+'=='+system+'; */\n'
 body+='/*@ assert '+name+r'_pointer: interface.netContext==&context; */'+'\n/*@ assert '+name+'_class_preserved: interface.ipv4Context.addrList[0].addr=='+host+' && interface.ipv4Context.addrList[0].subnetMask=='+mask+'; */\n}\n'
body+=r'/*@ assert deliberately_false: \false; */';entry=w/'entry.c';entry.write_text('#include "'+str(view/'ipv4/ipv4_misc.c')+'"\n_Static_assert(IPV4_ADDR_LIST_SIZE==1 && IPV4_STATS_SUPPORT==ENABLED,"Reviewed classifier capacity and counters");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('ipv4/ipv4_misc.c')]=str(view/'ipv4/ipv4_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls',helper];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',helper]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+('' if args.context=='target' else ',proofEvaGeneratedEntry');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 jobs=[('eva',ev),('independent',a)]
 if args.implementation=='modular':
  h=a.copy();h[h.index('-wp-fct')+1]=helper;h[h.index('-rte-initialized')+1]=helper;h[h.index('-wp-report-json')+1]=str(w/'helper/report.json');h[h.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',h))
 jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,helper,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
