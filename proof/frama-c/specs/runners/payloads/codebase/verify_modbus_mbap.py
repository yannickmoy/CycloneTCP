"""Investigate exact byte-level Modbus MBAP parsing with the actual endian helper."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--side',choices=['client','server'],required=True);p.add_argument('--unit',choices=['symbolic','fixed'],default='symbolic');p.add_argument('--mode',choices=['general','short'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();side=args.side;fn='modbus'+side.title()+'ParseMbapHeader';file='modbus/modbus_'+side+'_misc.c';profile=run/('modbus__modbus_'+side+'_misc.c');target=profile/fn;obj='context' if side=='client' else 'connection';field='responseAdu' if side=='client' else 'requestAdu';arr=obj+'->'+field;pos=arr+'Pos';out=arr+'Len';typ='ModbusClientContext' if side=='client' else 'ModbusClientConnection';minimum=1 if side=='client' else 2
length='(256*'+arr+'[4]+'+arr+'[5])';proto='(256*'+arr+'[2]+'+arr+'[3])';full=pos+'>=sizeof(ModbusHeader)';good='('+full+' && '+length+'>='+str(minimum)+' && '+proto+'==MODBUS_PROTOCOL_ID && '+length+'<=MODBUS_MAX_PDU_SIZE+1)';result='('+pos+'<sizeof(ModbusHeader)?ERROR_INVALID_LENGTH:('+length+'<'+str(minimum)+'?ERROR_INVALID_LENGTH:('+proto+'!=MODBUS_PROTOCOL_ID?ERROR_WRONG_IDENTIFIER:('+length+'>MODBUS_MAX_PDU_SIZE+1?ERROR_INVALID_LENGTH:NO_ERROR))))'
lines=[r' requires \valid_read(&'+pos+');',r' requires \initialized(&'+pos+');']
if args.mode=='short':
 lines+=[' requires '+pos+'<sizeof(ModbusHeader);',r' terminates \true;',r' exits \false;',r' assigns \result \from indirect:'+obj+',indirect:'+pos+';',r' ensures \result==ERROR_INVALID_LENGTH;']
else:
 lines+=[' requires '+full+r' ==> \object_pointer(&'+arr+'[0]);',' requires '+full+r' ==> \valid_read('+arr+'+(4 .. 5));',' requires '+full+r' ==> \initialized('+arr+'+(4 .. 5));',' requires '+full+' && '+length+'>='+str(minimum)+r' ==> \valid_read('+arr+'+(2 .. 3));',' requires '+full+' && '+length+'>='+str(minimum)+r' ==> \initialized('+arr+'+(2 .. 3));',' requires '+good+r' ==> \valid(&'+out+');']
 if side=='server':lines+=[' requires '+good+r' ==> \valid(&connection->requestUnitId);',' requires '+good+r' ==> \valid_read(&connection->requestAdu[6]);',' requires '+good+r' ==> \initialized(&connection->requestAdu[6]);']
 lines+=[r' terminates \true;',r' exits \false;',r' ensures \result=='+result+';',' behavior rejected:','  assumes !'+good+';',r'  assigns \result \from indirect:'+pos+',indirect:'+arr+'[2 .. 5],indirect:'+obj+';',' behavior accepted:','  assumes '+good+';',r'  assigns \result \from indirect:'+pos+',indirect:'+arr+'[2 .. 5],indirect:'+obj+';','  assigns '+out+r' \from '+arr+'[4 .. 5],indirect:'+obj+',indirect:'+pos+',indirect:'+arr+'[2 .. 5];','  ensures '+out+'==sizeof(ModbusHeader)+'+length+'-1;','  ensures '+out+'>='+str(6+minimum)+' && '+out+'<=sizeof(ModbusHeader)+MODBUS_MAX_PDU_SIZE;',r'  ensures \initialized(&'+out+');']
 if side=='server':lines+=['  assigns connection->requestUnitId \\from connection->requestAdu[6],indirect:connection,indirect:connection->requestAduPos,indirect:connection->requestAdu[2 .. 5];','  ensures connection->requestUnitId==connection->requestAdu[6];',r'  ensures \initialized(&connection->requestUnitId);']
 lines+=[' complete behaviors;',' disjoint behaviors;']
if side=='server' and args.mode=='general':
 i=next(i for i,x in enumerate(lines) if x.startswith('  assigns connection->requestUnitId'));clause=lines.pop(i);j=next(i for i,x in enumerate(lines) if x.startswith('  ensures '));lines.insert(j,clause)
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in [file,file[:-1]+'h']:
 old=(r/name).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];
 if args.mode=='short' and name.endswith('.c'):
  j=s.index('//Point to the beginning',s.index('error_t '+fn+'('));s=s[:j]+r'/*@ assert excluded_header: \false; */'+'\n   '+s[j:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "'+file[:-1]+'h"','#include "'+str(view/(file[:-1]+'h'))+'"');(view/name).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();s=old;i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "modbus/modbus_'+side+'.h"\n#include "'+str(view/(file[:-1]+'h'))+'"\n')
checks={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=file;old=subprocess.check_output(a);a[-1]=str(view/file);new=subprocess.check_output(a);assert old==new;checks[file]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MODBUS_'+side.upper()+'_SUPPORT ENABLED' in macros and re.search(r'^#define TRACE_DEBUG\(\.\.\.\)\s*$',macros,re.M)
entry=w/'entry.c';body=typ+' object;error_t error;\n object.'+field+'Pos=Frama_C_interval(0,6);\n error='+fn+'(&object);\n /*@ assert short_result: error==ERROR_INVALID_LENGTH; */\n /*@ assert untouched_short: !\\initialized(&object.'+field+'Len); */\n'
if args.mode=='general':
 body+=' object.'+field+'Pos=18446744073709551615ULL;\n object.'+field+'[4]=0;object.'+field+'[5]=0;\n error='+fn+'(&object);\n /*@ assert zero_length: error==ERROR_INVALID_LENGTH; */\n /*@ assert unread_protocol: !\\initialized(&object.'+field+'[2]); */\n'
 body+=' object.'+field+'[5]='+str(minimum)+';object.'+field+'[2]=0;object.'+field+'[3]=1;\n error='+fn+'(&object);\n /*@ assert wrong_protocol: error==ERROR_WRONG_IDENTIFIER; */\n'
 body+=' object.'+field+'[3]=0;object.'+field+'[4]=1;object.'+field+'[5]=0;\n error='+fn+'(&object);\n /*@ assert excessive_length: error==ERROR_INVALID_LENGTH; */\n'
 body+=' object.'+field+'[4]=0;object.'+field+'[5]='+str(minimum)+';\n'
 if side=='server':body+=' object.requestAdu[6]=Frama_C_interval(0,255);\n'
 body+=' error='+fn+'(&object);\n /*@ assert minimum_length: error==NO_ERROR && object.'+field+'Len=='+str(6+minimum)+'; */\n'
 body+=' object.'+field+'[5]=254;\n error='+fn+'(&object);\n /*@ assert maximum_length: error==NO_ERROR && object.'+field+'Len==260; */\n /*@ assert untouched_header: !\\initialized(&object.'+field+'[0]) && !\\initialized(&object.'+field+'[1]); */\n'
 if side=='server':body+=' /*@ assert saved_unit: object.requestUnitId==object.requestAdu[6]; */\n'
if args.unit=='fixed':body=body.replace('object.requestAdu[6]=Frama_C_interval(0,255);','object.requestAdu[6]=17;')
body+=r' /*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/file)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(file)]=str(view/file);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev];a[a.index('-then'):a.index('-then')]=[str(view/'common/cpu_endian.c'),'-inline-calls','swapInt16'];ev[ev.index('-main'):ev.index('-main')]=[str(view/'common/cpu_endian.c'),'-inline-calls','swapInt16']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
