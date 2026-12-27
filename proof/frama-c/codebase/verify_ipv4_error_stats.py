"""Verify IPv4 paired error counters with exact alias-aware increments."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--scope',choices=['unrestricted','separate-or-counter'],default='separate-or-counter');p.add_argument('--context',choices=['separate','alias'],default='separate');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'ipv4').mkdir(parents=True);fn='ipv4UpdateErrorStats';profile=run/'ipv4__ipv4_misc.c';target=profile/fn;groups=[('header','inHdrErrors','error==ERROR_INVALID_HEADER'),('address','inAddrErrors','error==ERROR_INVALID_ADDRESS'),('protocol','inUnknownProtos','error==ERROR_PROTOCOL_UNREACHABLE'),('length','inTruncatedPkts','error==ERROR_INVALID_LENGTH')];active='('+' || '.join(c for _,_,c in groups)+')';lines=[' requires '+active+r' ==> \valid_read(&interface->netContext);',' requires '+active+r' ==> \initialized(&interface->netContext);']
lines+=[' requires '+active+r' ==> \object_pointer(interface->netContext);']
for _,field,condition in groups:
 local='interface->ipv4IfStats.'+field;system='interface->netContext->ipv4SystemStats.'+field
 lines+=[' requires '+condition+r' ==> \valid(&'+local+r') && \valid(&'+system+');',' requires '+condition+r' ==> \initialized(&'+local+r') && \initialized(&'+system+');']
if args.scope=='separate-or-counter':
 for _,field,condition in groups:
  lines+=[' requires '+condition+r' ==> (\separated(interface,interface->netContext) || &interface->ipv4IfStats.'+field+'==&interface->netContext->ipv4SystemStats.'+field+');']
lines+=[r' terminates \true;',r' exits \false;',' behavior ignored:','  assumes !'+active+';',r'  assigns \nothing;']
for behavior,field,condition in groups:
 local='interface->ipv4IfStats.'+field;system='interface->netContext->ipv4SystemStats.'+field;postsystem=r'\old(interface->netContext)->ipv4SystemStats.'+field;alias='(&'+local+r'==\old(&'+system+'))'
 lines+=[' behavior '+behavior+':','  assumes '+condition+';','  assigns '+local+','+system+r' \from '+local+','+system+',indirect:interface,indirect:interface->netContext,indirect:error;',r'  ensures '+local+r'==(uint32_t)(\old('+local+')+1+('+alias+'?1:0));',r'  ensures '+postsystem+r'==(uint32_t)(\old('+system+')+1+('+alias+'?1:0));',r'  ensures \initialized(&'+local+r') && \initialized(&'+postsystem+');']
lines+=[' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['ipv4/ipv4_misc.c','ipv4/ipv4_misc.h']:
 source=(args.baseline_tree.resolve() if args.baseline_tree else r)/name;old=source.read_text();i=old.index('void '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;
 if old[z:i].strip():
  assert name.endswith('.h');a=i
 s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "ipv4/ipv4_misc.h"','#include "'+str(view/'ipv4/ipv4_misc.h')+'"');(view/name).write_text(s)
checks={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='ipv4/ipv4_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'ipv4/ipv4_misc.c');new=subprocess.check_output(a);assert old==new;checks['ipv4/ipv4_misc.c']={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define IPV4_STATS_SUPPORT ENABLED' in macros
entry=w/'entry.c';body=r'''NetInterface interface;NetContext context;
 error_t other=Frama_C_interval((-2147483647-1),-1);
 ipv4UpdateErrorStats((NetInterface*)0,other);
 /*@ assert untouched_ignored: !\initialized(&interface.netContext); */
 interface.netContext=&context;
 interface.ipv4IfStats.inHdrErrors=4294967295U;context.ipv4SystemStats.inHdrErrors=4294967294U;
 ipv4UpdateErrorStats(&interface,ERROR_INVALID_HEADER);
 /*@ assert header: interface.ipv4IfStats.inHdrErrors==0 && context.ipv4SystemStats.inHdrErrors==4294967295U; */
 /*@ assert partial: !\initialized(&interface.ipv4IfStats.inAddrErrors) && !\initialized(&context.ipv4SystemStats.inAddrErrors); */
 interface.ipv4IfStats.inAddrErrors=Frama_C_unsigned_int_interval(0,4294967295U);context.ipv4SystemStats.inAddrErrors=17;
 uint32_t oldAddress=interface.ipv4IfStats.inAddrErrors;
 ipv4UpdateErrorStats(&interface,ERROR_INVALID_ADDRESS);
 /*@ assert address: interface.ipv4IfStats.inAddrErrors==(uint32_t)(oldAddress+1) && context.ipv4SystemStats.inAddrErrors==18; */
 interface.ipv4IfStats.inUnknownProtos=0;context.ipv4SystemStats.inUnknownProtos=4294967295U;
 ipv4UpdateErrorStats(&interface,ERROR_PROTOCOL_UNREACHABLE);
 /*@ assert protocol: interface.ipv4IfStats.inUnknownProtos==1 && context.ipv4SystemStats.inUnknownProtos==0; */
 interface.ipv4IfStats.inTruncatedPkts=4294967295U;context.ipv4SystemStats.inTruncatedPkts=0;
 ipv4UpdateErrorStats(&interface,ERROR_INVALID_LENGTH);
 /*@ assert length: interface.ipv4IfStats.inTruncatedPkts==0 && context.ipv4SystemStats.inTruncatedPkts==1; */
 /*@ assert unrelated: !\initialized(&interface.ipv4IfStats.inDelivers) && !\initialized(&context.ipv4SystemStats.inDelivers); */
 /*@ assert deliberately_false: \false; */
''';
if args.context=='alias':
 body='union { struct { unsigned char pad[offsetof(NetContext,ipv4SystemStats)];NetInterface interface; } local; struct { unsigned char pad[offsetof(NetInterface,ipv4IfStats)];NetContext context; } system; } storage;\n storage.local.interface.netContext=&storage.system.context;\n'
 for behavior,field,condition in groups:
  local='storage.local.interface.ipv4IfStats.'+field;system='storage.system.context.ipv4SystemStats.'+field
  body+=r' /*@ assert alias_'+behavior+': &'+local+'==&'+system+'; */'+'\n '+local+'=4294967295U;\n ipv4UpdateErrorStats(&storage.local.interface,'+condition.split('==')[1]+');\n'+r' /*@ assert double_'+behavior+': '+local+'==1 && '+system+'==1; */'+'\n'
 body+=r' /*@ assert unrelated_alias: !\initialized(&storage.local.interface.ipv4IfStats.inNoRoutes); */'+'\n'+r' /*@ assert deliberately_false: \false; */'+'\n'
entry.write_text('#include "'+str(view/'ipv4/ipv4_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stddef.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('ipv4/ipv4_misc.c')]=str(view/'ipv4/ipv4_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];extra={(args.baseline_tree.resolve() if args.baseline_tree else r)/name for name in ['ipv4/ipv4_misc.c','ipv4/ipv4_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
