"""Verify enabled Ethernet error-counter mapping, conditional fields and uint32 wraparound."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);fn='ethUpdateErrorStats';profile=run/'core__ethernet_misc.c';target=profile/fn;groups=[('discards','inDiscards','(error==ERROR_INVALID_ADDRESS || error==ERROR_WRONG_IDENTIFIER)'),('errors','inErrors','(error==ERROR_INVALID_LENGTH || error==ERROR_WRONG_CHECKSUM)'),('unknown','inUnknownProtos','error==ERROR_INVALID_PROTOCOL')];lines=[]
for _,field,condition in groups:lines+=[' requires '+condition+r' ==> \valid(&interface->ifStats.'+field+');',' requires '+condition+r' ==> \initialized(&interface->ifStats.'+field+');']
lines+=[r' terminates \true;',r' exits \false;',' behavior ignored:','  assumes '+' && '.join('!('+c+')' for _,_,c in groups)+';',r'  assigns \nothing;']
for behavior,field,condition in groups:lines+=[' behavior '+behavior+':','  assumes '+condition+';','  assigns interface->ifStats.'+field+r' \from interface->ifStats.'+field+',indirect:interface,indirect:error;',r'  ensures interface->ifStats.'+field+r'==(uint32_t)(\old(interface->ifStats.'+field+')+1);',r'  ensures \initialized(&interface->ifStats.'+field+');']
lines+=[' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
 source=(args.baseline_tree.resolve() if args.baseline_tree else r)/name;old=source.read_text();i=old.index('void '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"');(view/name).write_text(s)
checks={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/ethernet_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet_misc.c');new=subprocess.check_output(a);assert old==new;checks['core/ethernet_misc.c']={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define NET_IF_STATS_SUPPORT ENABLED' in macros
entry=w/'entry.c';body=r'''NetInterface interface;
 error_t other=Frama_C_interval((-2147483647-1),2147483647);
 if(other!=ERROR_INVALID_ADDRESS && other!=ERROR_WRONG_IDENTIFIER && other!=ERROR_INVALID_LENGTH && other!=ERROR_WRONG_CHECKSUM && other!=ERROR_INVALID_PROTOCOL){
  ethUpdateErrorStats((NetInterface*)0,other);
 }
 /*@ assert untouched_ignored: !\initialized(&interface.ifStats.inDiscards); */
 interface.ifStats.inDiscards=4294967295U;
 ethUpdateErrorStats(&interface,ERROR_INVALID_ADDRESS);
 /*@ assert wrapped: interface.ifStats.inDiscards==0; */
 /*@ assert partial_discards: !\initialized(&interface.ifStats.inErrors) && !\initialized(&interface.ifStats.inUnknownProtos); */
 ethUpdateErrorStats(&interface,ERROR_WRONG_IDENTIFIER);
 /*@ assert discard_pair: interface.ifStats.inDiscards==1; */
 interface.ifStats.inErrors=Frama_C_unsigned_int_interval(0,4294967295U);
 uint32_t oldErrors=interface.ifStats.inErrors;
 ethUpdateErrorStats(&interface,ERROR_INVALID_LENGTH);
 /*@ assert first_error: interface.ifStats.inErrors==(uint32_t)(oldErrors+1); */
 ethUpdateErrorStats(&interface,ERROR_WRONG_CHECKSUM);
 /*@ assert second_error: interface.ifStats.inErrors==(uint32_t)(oldErrors+2); */
 interface.ifStats.inUnknownProtos=4294967295U;
 ethUpdateErrorStats(&interface,ERROR_INVALID_PROTOCOL);
 /*@ assert protocol_wrap: interface.ifStats.inUnknownProtos==0; */
 /*@ assert unrelated: !\initialized(&interface.netContext); */
 /*@ assert deliberately_false: \false; */
''';entry.write_text('#include "'+str(view/'core/ethernet_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet_misc.c')]=str(view/'core/ethernet_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];extra={(args.baseline_tree.resolve() if args.baseline_tree else r)/name for name in ['core/ethernet_misc.c','core/ethernet_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
