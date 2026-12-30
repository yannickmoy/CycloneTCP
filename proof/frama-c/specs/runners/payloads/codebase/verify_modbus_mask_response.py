"""Mask-write response parser with exact echo acceptance and conditional field initialization."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'common').mkdir();fn='modbusClientParseMaskWriteRegResp';wire='ModbusMaskWriteRegResp';source='modbus/modbus_client_pdu.c';profile=run/'modbus__modbus_client_pdu.c';target=profile/fn;helpers=['modbusClientGetResponsePdu','swapInt16'];inline=','.join(helpers)
response='(('+wire+' *)(&context->responseAdu[7]))';field=lambda n:response+'->'+n;swap=lambda x:'((('+x+' & 255) << 8) | (('+x+' & 65280) >> 8))';long='context->responseAduLen>=14';codeok=field('functionCode')+'==22';addrmatch=swap(field('referenceAddr'))+'==address';andmatch=swap(field('andMask'))+'==andMask';ormatch=swap(field('orMask'))+'==orMask'
spec='/*@\n'+r' requires \valid_read(context);'+'\n'+r' requires \initialized(&context->responseAduLen);'+'\n'
condition=long
for n,match in [('functionCode',codeok),('referenceAddr',addrmatch),('andMask',andmatch),('orMask',ormatch)]:spec+=' requires '+condition+r' ==> \initialized(&'+field(n)+');\n';condition+=' && '+match
spec+=r' terminates \true; exits \false;'+'\n'+r' assigns \result \from indirect:context,indirect:context->responseAduLen,indirect:context->responseAdu[7 .. 13],indirect:address,indirect:andMask,indirect:orMask;'+'\n'+r' ensures \result==('+long+' ? ('+codeok+' && '+addrmatch+' && '+andmatch+' && '+ormatch+' ? NO_ERROR : ERROR_INVALID_RESPONSE) : ERROR_INVALID_LENGTH);\n*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text(encoding='latin-1');i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['modbus_client_pdu','modbus_client_misc']:s=s.replace('#include "modbus/'+h+'.h"','#include "'+str(view/'modbus'/(h+'.h'))+'"')
 (view/rel).write_text(s,encoding='latin-1')
old=(r/'modbus/modbus_client_misc.h').read_text();s=old;i=s.index('void *modbusClientGetResponsePdu(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ */\n'+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);(view/'modbus/modbus_client_misc.h').write_text(s)
old=(r.parent/'Common/cpu_endian.h').read_text();s=old;i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+'/*@ */\n'+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);(view/'common/cpu_endian.h').write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "modbus/modbus_client.h"\n#include "'+str(view/'modbus/modbus_client_misc.h')+'"\n#include "'+str(view/'modbus/modbus_client_pdu.h')+'"\n');helper=view/'helpers.c';bodies=[]
for name in helpers:
 file=r.parent/'Common/cpu_endian.c' if name=='swapInt16' else r/'modbus/modbus_client_misc.c';s=file.read_text();ff=next(x for x in inventory.definitions(s) if x['name']==name);bodies.append(s[ff['start']:ff['end']])
helper.write_text('#include "'+str(profileh)+'"\n'+'\n'.join(bodies)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(helper)+'"\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new
body=r'''
ModbusClientContext context;context.responseAduLen=Frama_C_interval(0,13);error_t error=modbusClientParseMaskWriteRegResp(&context,42,0x1234,0xABCD);
/*@ assert short_response: error==ERROR_INVALID_LENGTH; */
context.responseAduLen=Frama_C_unsigned_long_long_interval(14,18446744073709551615ULL);context.responseAdu[7]=0;error=modbusClientParseMaskWriteRegResp(&context,42,0x1234,0xABCD);
/*@ assert wrong_opcode: error==ERROR_INVALID_RESPONSE; */
ModbusMaskWriteRegResp *response=(ModbusMaskWriteRegResp*)(&context.responseAdu[7]);response->functionCode=22;response->referenceAddr=HTONS(42);error=modbusClientParseMaskWriteRegResp(&context,43,0x1234,0xABCD);
/*@ assert wrong_address: error==ERROR_INVALID_RESPONSE; */
response->andMask=HTONS(0x1234);error=modbusClientParseMaskWriteRegResp(&context,42,0x5678,0xABCD);
/*@ assert wrong_and: error==ERROR_INVALID_RESPONSE; */
response->orMask=HTONS(0xABCD);error=modbusClientParseMaskWriteRegResp(&context,42,0x1234,0x5678);
/*@ assert wrong_or: error==ERROR_INVALID_RESPONSE; */
error=modbusClientParseMaskWriteRegResp(&context,42,0x1234,0xABCD);
/*@ assert accepted: error==NO_ERROR; */
static const ModbusClientContext ro={.responseAduLen=13};error=modbusClientParseMaskWriteRegResp((ModbusClientContext*)&ro,0,0,0);
/*@ assert readonly_short: error==ERROR_INVALID_LENGTH; */
/*@ assert deliberately_false: \false; */
''';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
a[a.index('-then'):a.index('-then')]=['-inline-calls',inline,'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',inline,'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
