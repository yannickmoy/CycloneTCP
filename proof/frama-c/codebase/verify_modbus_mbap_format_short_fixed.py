"""Modbus header generation with actual endian and no-RTOS clock bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--side',choices=['client','server'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();side=args.side;client=side=='client';fn='modbus'+side.title()+'FormatMbapHeader';source='modbus/modbus_'+side+'_misc.c';profile=run/source.replace('/','__');target=profile/fn;obj='context' if client else 'connection';field='requestAdu' if client else 'responseAdu';arr=obj+'->'+field;typ='ModbusClientContext' if client else 'ModbusClientConnection';clock=r.parent/'Common/os_port_none.c';active='connection->requestAduPos>=sizeof(ModbusHeader)';guard='' if client else '('+active+') ==> '
spec='/*@\n'
if client:spec+=r''' requires \valid(context);
 requires \initialized(&context->transactionId) && \initialized(&context->unitId);
 requires \initialized(&systemTicks);
'''
else:spec+=r''' requires \valid_read(&connection->requestAduPos);
 requires \initialized(&connection->requestAduPos);
 requires connection->requestAduPos>=sizeof(ModbusHeader) ==> \valid(connection);
 requires connection->requestAduPos>=sizeof(ModbusHeader) ==> \initialized(connection->requestAdu+(0 .. 3)) && \initialized(&connection->requestAdu[6]);
'''
spec+=r' terminates \true;'+'\n'+r' exits \false;'+'\n'
if not client:spec+=' behavior rejected:\n assumes !('+active+');\n'+r' assigns \result \from indirect:connection,indirect:connection->requestAduPos;'+'\n'+r' ensures \result==ERROR_INVALID_LENGTH;'+'\n behavior accepted:\n assumes '+active+';\n'
ind='indirect:'+obj+('' if client else ',indirect:connection->requestAduPos');data='length,'+('context->transactionId,context->unitId' if client else 'connection->requestAdu[0 .. 3],connection->requestAdu[6]');spec+=' assigns '+arr+r'[0 .. 6] \from '+data+','+ind+';\n'
for fld,dep in [(field+'Len','length,'),(field+'Pos',''),('state','')]+([('transactionId','context->transactionId,'),('timestamp','systemTicks,')] if client else []):spec+=' assigns '+obj+'->'+fld+r' \from '+dep+ind+';\n'
spec+=r' assigns \result \from '+ind+';\n'+r' ensures \result==NO_ERROR;'+'\n'
for fld in [field+'Len',field+'Pos','state']+(['transactionId','timestamp'] if client else []):spec+=r' ensures \initialized(&'+obj+'->'+fld+');\n'
spec+=' ensures '+obj+'->'+field+'Len==(size_t)(length+sizeof(ModbusHeader));\n ensures '+obj+'->'+field+'Pos==0;\n ensures '+obj+'->state=='+('MODBUS_CLIENT_STATE_SENDING' if client else 'MODBUS_CONNECTION_STATE_SEND')+';\n'
if client:spec+=' ensures context->transactionId==(uint16_t)(\\old(context->transactionId)+1);\n ensures '+arr+'[0]==context->transactionId/256 && '+arr+'[1]==context->transactionId%256;\n ensures '+arr+'[2]==0 && '+arr+'[3]==0 && '+arr+'[6]==context->unitId;\n'
else:spec+=' ensures '+arr+'[0]==connection->requestAdu[0] && '+arr+'[1]==connection->requestAdu[1] && '+arr+'[2]==connection->requestAdu[2] && '+arr+'[3]==connection->requestAdu[3] && '+arr+'[6]==connection->requestAdu[6];\n'
spec+=' ensures '+arr+'[4]==((uint16_t)(length+1))/256 && '+arr+'[5]==((uint16_t)(length+1))%256;\n'+r' ensures \initialized('+arr+'+(0 .. 6));\n'
if not client:spec+=' complete behaviors;\n disjoint behaviors;\n'
spec+='*/\n'
assert not client
spec=spec.replace(' requires \\initialized(&connection->requestAduPos);',' requires \\initialized(&connection->requestAduPos);\n requires connection->requestAduPos<sizeof(ModbusHeader);')
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];
 if rel.endswith('.c'):
  ff=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[ff['body_start']:ff['end']];mark='   //Point to the beginning of the request ADU';assert body.count(mark)==1;body=body.replace(mark,r'   /*@ assert excluded_header: \false; */'+'\n'+mark);s=s[:ff['body_start']]+body+s[ff['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "'+source[:-1]+'h"','#include "'+str(view/(source[:-1]+'h'))+'"');(view/rel).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();s=old;i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "modbus/modbus_'+side+'.h"\n#include "'+str(view/(source[:-1]+'h'))+'"\n');unit=w/'unit.c';unit.write_text(('#include "'+str(clock)+'"\n' if client else '')+'#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new
# Audit each target body in amalgamated versus separate native preprocessing.
an[-1]=str(unit);joined=subprocess.check_output(an,text=True);original=new.decode();f1=next(x for x in inventory.definitions(original) if x['name']==fn);f2=next(x for x in inventory.definitions(joined) if x['name']==fn);assert v.verify.tokens(original[f1['start']:f1['end']])==v.verify.tokens(joined[f2['start']:f2['end']]);v.write_json(w/'source-audit.json',{'native_preprocessing_identical':True,'target_body_unchanged_in_amalgamation':True,'clock_actual_body_included':client,'swap_actual_body_contracts_removed':True})
body=''
if client:body+='systemTicks=Frama_C_unsigned_int_interval(0,UINT32_MAX);\n'
else:body+='{' +typ+' c;c.requestAduPos=Frama_C_interval(0,6);error_t e='+fn+'(&c,SIZE_MAX);\n'+r'/*@ assert rejected: e==ERROR_INVALID_LENGTH; */'+'\n'+r'/*@ assert rejected_frame: !\initialized(&c.responseAduLen) && !\initialized(&c.responseAdu[0]); */'+'}\n'
for k,length in enumerate(['0','253','65535','65536','SIZE_MAX-7','SIZE_MAX-6','SIZE_MAX']):
 body+='{'+typ+' c;size_t length='+length+';'
 if client:body+='c.transactionId='+('65535' if k%2 else '17')+';c.unitId=19;'
 else:body+='c.requestAduPos='+('SIZE_MAX' if k%2 else '7')+';c.requestAdu[0]=18;c.requestAdu[1]=52;c.requestAdu[2]=86;c.requestAdu[3]=120;c.requestAdu[6]=19;'
 body+='c.'+field+'[MODBUS_MAX_ADU_SIZE-1]=77;error_t e='+fn+'(&c,length);\n'
 terms=['e==NO_ERROR','c.'+field+'Len==(size_t)(length+7)','c.'+field+'Pos==0','c.state=='+('MODBUS_CLIENT_STATE_SENDING' if client else 'MODBUS_CONNECTION_STATE_SEND'),'c.'+field+'[MODBUS_MAX_ADU_SIZE-1]==77',r'\initialized(c.'+field+'+(0 .. 6))','c.'+field+'[4]==((uint16_t)(length+1))/256 && c.'+field+'[5]==((uint16_t)(length+1))%256']
 if client:terms+=['c.transactionId=='+('0' if k%2 else '18'),r'\initialized(&c.timestamp)',r'!\initialized(&c.socket) && !\initialized(&c.responseAdu[0])']
 else:terms+=['c.responseAdu[0]==18 && c.responseAdu[1]==52 && c.responseAdu[2]==86 && c.responseAdu[3]==120 && c.responseAdu[6]==19',r'!\initialized(&c.requestAdu[4]) && !\initialized(&c.requestAdu[5])',r'!\initialized(&c.socket)']
 body+=''.join('/*@ assert case_'+str(k)+'_'+str(j)+': '+t+'; */\n' for j,t in enumerate(terms))+'}\n'
body='{ModbusClientConnection c;c.requestAduPos=Frama_C_interval(0,6);error_t e='+fn+'(&c,SIZE_MAX);\n'+r'/*@ assert rejected: e==ERROR_INVALID_LENGTH; */'+'\n'+r'/*@ assert untouched: !\initialized(&c.responseAduLen) && !\initialized(&c.responseAdu[0]) && !\initialized(&c.socket); */'+'}\n'+'{static const ModbusClientConnection c={.requestAduPos=6};error_t e='+fn+'((ModbusClientConnection*)&c,0);\n'+r'/*@ assert readonly: e==ERROR_INVALID_LENGTH && c.requestAduPos==6 && c.responseAduLen==0; */'+'}\n'+r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
inline='swapInt16'+(',osGetSystemTime' if client else '');a[a.index('-then'):a.index('-then')]=[str(view/'common/cpu_endian.c'),'-inline-calls',inline,'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=[str(view/'common/cpu_endian.c'),'-inline-calls',inline,'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,clock,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
