"""Investigate enabled Ethernet packet counters with actual destination comparison and ordered writes."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--side',choices=['in','out'],required=True);p.add_argument('--mode',choices=['general','classified'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);side=args.side;fn='ethUpdate'+side.title()+'Stats';profile=run/'core__ethernet_misc.c';target=profile/fn;fields=[side+x for x in ['NUcastPkts','BroadcastPkts','MulticastPkts','UcastPkts']]+(['outOctets'] if side=='out' else []);loc=lambda f:'interface->ifStats.'+f
lines=[r' requires \valid_read(destMacAddr);',r' requires \initialized(&destMacAddr->b[0]+(0 .. 5));']
for f in fields:lines+=[' requires \\valid(&'+loc(f)+');',' requires \\initialized(&'+loc(f)+');']
if args.mode=='classified' and side=='out':lines += [r' requires \separated(destMacAddr,&interface->ifStats.outOctets);']
lines += [r' terminates \true;',r' exits \false;']
for f in fields:
 deps=','.join(loc(x) for x in fields)+',destMacAddr->b[0 .. 5],indirect:interface,indirect:destMacAddr,indirect:destMacAddr->b[0 .. 5],indirect:MAC_BROADCAST_ADDR.b[0 .. 5]'+(',length,indirect:length' if side=='out' else '')
 lines+=[' assigns '+loc(f)+r' \from '+deps+';',' ensures \\initialized(&'+loc(f)+');'] if False else []
# All assigns precede postconditions.
for f in fields:lines += [' assigns '+loc(f)+r' \from '+deps+';']
for f in fields:
 typ='uint32_t' if 'NUcast' in f else 'uint64_t';old=r'\old('+loc(f)+')'
 if f=='outOctets':post=loc(f)+'==(uint64_t)('+old+'+length)'
 else:post=loc(f)+'=='+old+' || '+loc(f)+'==('+typ+')('+old+'+1)'
 lines += [' ensures '+post+';',' ensures \\initialized(&'+loc(f)+');']
if args.mode=='classified':
 broadcast=' && '.join('destMacAddr->b['+str(i)+']==255' for i in range(6));multi='destMacAddr->b[0]%2==1';cases=[('BroadcastPkts',broadcast),('MulticastPkts','!('+broadcast+') && '+multi),('UcastPkts','!('+broadcast+') && !('+multi+')'),('NUcastPkts','('+broadcast+') || '+multi)]
 for suffix,cond in cases:
  f=side+suffix;typ='uint32_t' if suffix=='NUcastPkts' else 'uint64_t';lines+=[' ensures '+loc(f)+'==('+typ+r')(\old('+loc(f)+r')+(\old('+cond+')?1:0));']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
 source=r/name;old=source.read_text();i=old.index('void '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"');(view/name).write_text(s)
aux=view/'core/ethernet.c';aux.write_text((r/'core/ethernet.c').read_text().replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"'))
checks={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/ethernet_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet_misc.c');new=subprocess.check_output(a);assert old==new;checks['core/ethernet_misc.c']={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define NET_IF_STATS_SUPPORT ENABLED' in macros
entry=w/'entry.c';calls=[]
for k,bs in enumerate([[255]*6,[1,0,0,0,0,0],[2,0,0,0,0,0]]):
 calls+=['{ NetInterface interface;MacAddr mac;']
 for i,val in enumerate(bs):calls+=['mac.b['+str(i)+']='+str(val)+';']
 for f in fields:calls+=[loc(f).replace('interface->','interface.')+'='+('4294967295U' if 'NUcast' in f else '18446744073709551615ULL')+';']
 calls+=[fn+'(&interface,&mac'+(',2' if side=='out' else '')+');']
 selected={'NUcastPkts':k<2,'BroadcastPkts':k==0,'MulticastPkts':k==1,'UcastPkts':k==2}
 for f in fields:
  expected='1' if f=='outOctets' else ('0' if selected[f[len(side):]] else ('4294967295U' if 'NUcast' in f else '18446744073709551615ULL'))
  calls+=['/*@ assert case_'+str(k)+'_'+f+': '+loc(f).replace('interface->','interface.')+'=='+expected+'; */']
 calls+=['/*@ assert untouched_'+str(k)+': !\\initialized(&interface.netContext); */','}']
calls += ['/*@ assert deliberately_false: \\false; */'];body='\n'.join(calls)
entry.write_text('#include "'+str(view/'core/ethernet_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet_misc.c')]=str(view/'core/ethernet_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a.insert(a.index('-then'),str(aux));a+=['-wp-init-const','-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev.insert(ev.index('-then'),str(aux));i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];extra={r/name for name in ['core/ethernet_misc.c','core/ethernet_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
