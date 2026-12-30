"""Investigate destination MAC filtering with enabled VLAN traversal and explicit zero-bound scopes."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--mode',choices=['general','zero-bound','zero-bound-values','zero-bound-expanded'],default='general');p.add_argument('--context',choices=['full','target'],default='target');args=p.parse_args();args.implementation='inlined';run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);fn='ethCheckDestAddr';profile=run/'core__ethernet_misc.c';target=profile/fn
pred=r"""/*@
 predicate destMacEqual{L}(MacAddr *a,MacAddr *b) = \forall integer j;0<=j<6 ==> a->b[j]==b->b[j];
 predicate destBroadcast{L}(MacAddr *a) = \forall integer j;0<=j<6 ==> a->b[j]==255;
 predicate destMulticast{L}(MacAddr *a) = a->b[0]%2==1;
 predicate destAcceptedLocal{L}(NetInterface *interface,MacAddr *a) = destMacEqual(a,&interface->macAddr) || destBroadcast(a) || (destMulticast(a) && (\exists integer j;0<=j<MAC_ADDR_FILTER_SIZE && interface->macAddrFilter[j].refCount>0 && destMacEqual(a,&interface->macAddrFilter[j].addr)));
*/
"""
lines=[r' requires \valid_read(&interface->netContext);',r' requires \initialized(&interface->netContext);',r' requires \valid_read(&interface->netContext->numInterfaces);',r' requires \initialized(&interface->netContext->numInterfaces);',r' requires \valid_read(macAddr);',r' requires \valid_read((char*)macAddr+(0 .. 5));',r' requires \initialized((char*)macAddr+(0 .. 5));',r' requires \initialized(macAddr->b+(0 .. 5));']
if args.mode=='general':
 lines += [r' requires \forall NetInterface *node; \forall integer k; 0<=k<=interface->netContext->numInterfaces && nicLogicalReached(interface,node,k) ==> \object_pointer(node) && \valid_read(&node->macAddr) && \valid_read((char*)&node->macAddr+(0 .. 5));',r' requires \forall NetInterface *node; \forall integer k; 0<=k<=interface->netContext->numInterfaces && nicLogicalReached(interface,node,k) ==> \initialized((char*)&node->macAddr+(0 .. 5)) && \initialized(node->macAddr.b+(0 .. 5));',r' requires \forall NetInterface *node; \forall integer k; 0<=k<interface->netContext->numInterfaces && nicLogicalReached(interface,node,k) && nicLogicalZero(node) ==> \valid_read(&node->parent);',r' requires \forall NetInterface *node; \forall integer k; 0<=k<interface->netContext->numInterfaces && nicLogicalReached(interface,node,k) && nicLogicalZero(node) ==> \initialized(&node->parent) && (node->parent==\null || \object_pointer(node->parent));']
else:lines += [' requires interface->netContext->numInterfaces==0;',r' requires \object_pointer(interface);',r' requires \valid_read(&interface->macAddr);',r' requires \valid_read((char*)&interface->macAddr+(0 .. 5));',r' requires \initialized((char*)&interface->macAddr+(0 .. 5));',r' requires \initialized(interface->macAddr.b+(0 .. 5));']
filtering='(!destBroadcast((MacAddr*)macAddr) && destMulticast((MacAddr*)macAddr))'
lines += [' requires '+filtering+r' ==> (\forall integer j;0<=j<MAC_ADDR_FILTER_SIZE ==> \valid_read(&interface->macAddrFilter[j].refCount));',' requires '+filtering+r' ==> (\forall integer j;0<=j<MAC_ADDR_FILTER_SIZE ==> \initialized(&interface->macAddrFilter[j].refCount));',' requires '+filtering+r' ==> (\forall integer j;0<=j<MAC_ADDR_FILTER_SIZE && interface->macAddrFilter[j].refCount>0 ==> \valid_read(&interface->macAddrFilter[j].addr) && \valid_read((char*)&interface->macAddrFilter[j].addr+(0 .. 5)));',' requires '+filtering+r' ==> (\forall integer j;0<=j<MAC_ADDR_FILTER_SIZE && interface->macAddrFilter[j].refCount>0 ==> \initialized((char*)&interface->macAddrFilter[j].addr+(0 .. 5)) && \initialized(interface->macAddrFilter[j].addr.b+(0 .. 5)));',r' terminates \true;',r' exits \false;']
if args.mode=='general':lines += [r' assigns \result;']
else:lines += [r' assigns \result \from macAddr->b[0 .. 5],interface->macAddr.b[0 .. 5],{interface->macAddrFilter[j].refCount | integer j; 0<=j<MAC_ADDR_FILTER_SIZE},{interface->macAddrFilter[j].addr.b[k] | integer j,k;0<=j<MAC_ADDR_FILTER_SIZE && 0<=k<6},indirect:interface,indirect:macAddr,indirect:interface->netContext,indirect:interface->netContext->numInterfaces,indirect:macAddr->b[0 .. 5],indirect:interface->macAddr.b[0 .. 5],indirect:{interface->macAddrFilter[j].refCount | integer j;0<=j<MAC_ADDR_FILTER_SIZE},indirect:{interface->macAddrFilter[j].addr.b[k] | integer j,k;0<=j<MAC_ADDR_FILTER_SIZE && 0<=k<6},indirect:MAC_BROADCAST_ADDR.b[0 .. 5];']
lines += [r' ensures \result==NO_ERROR || \result==ERROR_INVALID_ADDRESS;']
if args.mode=='zero-bound-values':lines += [r' ensures (\result==NO_ERROR) <==> destAcceptedLocal(interface,(MacAddr*)macAddr);']
if args.mode=='zero-bound-expanded':
 lines=[x for x in lines if not x.startswith(' requires '+filtering)]
 idx=next(i for i,x in enumerate(lines) if x.startswith(' terminates'))
 expanded=[]
 for j in range(12):
  loc='interface->macAddrFilter['+str(j)+']'
  expanded+=[' requires '+filtering+r' ==> \valid_read(&'+loc+'.refCount);',' requires '+filtering+r' ==> \initialized(&'+loc+'.refCount);',' requires ('+filtering+' && '+loc+r'.refCount>0) ==> \valid_read(&'+loc+'.addr) && \\valid_read((char*)&'+loc+'.addr+(0 .. 5));',' requires ('+filtering+' && '+loc+r'.refCount>0) ==> \initialized((char*)&'+loc+'.addr+(0 .. 5)) && \\initialized('+loc+'.addr.b+(0 .. 5));']
 lines[idx:idx]=expanded
 refs=','.join('interface->macAddrFilter['+str(j)+'].refCount' for j in range(12));addrs=','.join('interface->macAddrFilter['+str(j)+'].addr.b[0 .. 5]' for j in range(12))
 lines=[x.replace('indirect:{interface->macAddrFilter[j].refCount | integer j;0<=j<MAC_ADDR_FILTER_SIZE}',','.join('indirect:'+y for y in refs.split(','))).replace('indirect:{interface->macAddrFilter[j].addr.b[k] | integer j,k;0<=j<MAC_ADDR_FILTER_SIZE && 0<=k<6}',','.join('indirect:'+y for y in addrs.split(','))).replace('{interface->macAddrFilter[j].refCount | integer j; 0<=j<MAC_ADDR_FILTER_SIZE}',refs).replace('{interface->macAddrFilter[j].addr.b[k] | integer j,k;0<=j<MAC_ADDR_FILTER_SIZE && 0<=k<6}',addrs) for x in lines]
spec='/*@\n'+'\n'.join(lines)+'\n*/\n' 
for name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
 source=(args.baseline_tree.resolve() if args.baseline_tree else r)/name;old=source.read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if name.endswith('.c'):
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];oldloop='for(i = 0; i < MAC_ADDR_FILTER_SIZE; i++)';assert oldloop in body;invs=r'/*@ loop invariant bound: 0<=i<=MAC_ADDR_FILTER_SIZE; loop invariant error_code: error==ERROR_INVALID_ADDRESS; loop assigns i,entry,error; loop variant MAC_ADDR_FILTER_SIZE-i; */';body=body.replace(oldloop,invs+'\n         '+oldloop);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"');(view/name).write_text(s)
for name in ['core/nic.c','core/nic.h']:
 old=(r/name).read_text();i=old.index('NetInterface *nicGetLogicalInterface(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+old[i:]
 if name.endswith('.c') and args.mode!='general':
  f=next(x for x in inventory.definitions(s) if x['name']=='nicGetLogicalInterface');body=s[f['body_start']:f['end']];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S);oldloop='for(i = 0; i < context->numInterfaces; i++)';body=body.replace(oldloop,r'/*@ loop invariant zero_bound: i==0 && context->numInterfaces==0; loop assigns i; loop variant context->numInterfaces-i; */'+'\n   '+oldloop).replace('//Check whether a valid MAC address',r'/*@ assert excluded_parent_walk: \false; */'+'\n      //Check whether a valid MAC address');s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/nic.h"','#include "'+str(view/'core/nic.h')+'"');(view/name).write_text(s)
(view/'core/ethernet.c').write_text((r/'core/ethernet.c').read_text().replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"'))
(view/'core/net.h').write_text((r/'core/net.h').read_text().replace('#include "core/nic.h"','#include "'+str(view/'core/nic.h')+'"'))
(view/'profile.h').write_text('#include "'+str(view/'core/net.h')+'"\n'+pred+'#include "'+str(view/'core/ethernet_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/ethernet_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define ETH_VLAN_SUPPORT ENABLED' in macros and '#define IGMP_ROUTER_SUPPORT DISABLED' in macros
entry=w/'entry.c';body='NetInterface interface;NetContext context;MacAddr mac;\ninterface.netContext=&context;context.numInterfaces=0;\n'
for j in range(6):body+='interface.macAddr.b['+str(j)+']='+str(2 if j==0 else 0)+';mac.b['+str(j)+']=255;\n'
body+='error_t error=ethCheckDestAddr(&interface,&mac);\n/*@ assert broadcast: error==NO_ERROR; */\n'
for j in range(6):body+='mac.b['+str(j)+']='+str(2 if j==0 else 0)+';\n'
body+='error=ethCheckDestAddr(&interface,&mac);\n/*@ assert own: error==NO_ERROR; */\nmac.b[0]=4;error=ethCheckDestAddr(&interface,&mac);\n/*@ assert wrong_unicast: error==ERROR_INVALID_ADDRESS; */\n'
for j in range(12):body+='interface.macAddrFilter['+str(j)+'].refCount=0;\n'
body+='mac.b[0]=1;error=ethCheckDestAddr(&interface,&mac);\n/*@ assert no_filter: error==ERROR_INVALID_ADDRESS; */\ninterface.macAddrFilter[5].refCount=4294967295U;\n'
for j in range(6):body+='interface.macAddrFilter[5].addr.b['+str(j)+']='+str(1 if j==0 else 0)+';\n'
body+='error=ethCheckDestAddr(&interface,&mac);\n/*@ assert matched: error==NO_ERROR; */\n/*@ assert unused: !\\initialized(&interface.parent) && !\\initialized(&interface.macAddrFilter[0].addr.b[0]); */\n'
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/ethernet_misc.c')+'"\n#include <__fc_builtin.h>\n_Static_assert(MAC_ADDR_FILTER_SIZE==12 && sizeof(MacAddr)==6,"Reviewed filter size");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet_misc.c')]=str(view/'core/ethernet_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-init-const','-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
a[a.index('-then'):a.index('-then')]=[str(view/'core/nic.c'),str(view/'core/ethernet.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'core/nic.c'),str(view/'core/ethernet.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls','nicGetLogicalInterface'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','nicGetLogicalInterface']
extra={(args.baseline_tree.resolve() if args.baseline_tree else r)/name for name in ['core/ethernet_misc.c','core/ethernet_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+('' if args.context=='target' else ',proofEvaGeneratedEntry');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 jobs=[('eva',ev),('independent',a)]
 if args.implementation=='modular':
  h=list(a);h[h.index('-wp-fct')+1]='nicGetLogicalInterface';h[h.index('-rte-initialized')+1]='nicGetLogicalInterface';h[h.index('-wp-report-json')+1]=str(w/'helper/report.json');h[h.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',h))
 jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'nicGetLogicalInterface','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
