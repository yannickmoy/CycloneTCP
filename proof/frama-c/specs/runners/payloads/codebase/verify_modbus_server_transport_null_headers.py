"""Modbus transport null-socket scopes and SendData diagnostic with actual socket bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['SendData','ReceiveData'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);(view/'core').mkdir();kind=args.function;fn='modbusServer'+kind;source='modbus/modbus_server_transport.c';profile=run/'modbus__modbus_server_transport.c';template='modbusServerSendData';target=profile/template;establish=kind=='EstablishConnection';send=kind=='SendData';output='written' if send else 'received';helpers=['socketConnect'] if establish else ['socketSend','socketSendTo'] if send else ['socketReceive','socketReceiveFrom']
req=[r'\valid_read(&connection->socket)',r'\initialized(&connection->socket) && connection->socket==\null']
if not establish:req +=[r'\valid_read(&connection->tlsContext)',r'\initialized(&connection->tlsContext) && connection->tlsContext==\null',output+r'!=\null ==> \valid('+output+')']
deps='indirect:connection,indirect:connection->socket'+('' if establish else ',indirect:connection->tlsContext')
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true; exits \false;'+'\n'
if establish:spec+=r' assigns \result \from '+deps+';\n'+r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'
else:
 for label,cond in [('no_output',output+r'==\null'),('output',output+r'!=\null')]:
  spec+=' behavior '+label+':\n assumes '+cond+';\n'+r' assigns \result \from '+deps+';\n'
  if label=='output':spec+=' assigns *'+output+r' \from indirect:'+output+(',indirect:connection,indirect:connection->tlsContext' if not send else '')+';\n'
  spec+=r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'
  if label=='output':spec+=' ensures *'+output+r'==0 && \initialized('+output+');\n'
 spec+=' complete behaviors; disjoint behaviors;\n'
spec+='*/\n'
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_server_transport.h"','#include "'+str(view/'modbus/modbus_server_transport.h')+'"');(view/rel).write_text(s)
sh=(r/'core/socket.h').read_text();shclean=sh
for name in helpers:
 i=shclean.index('error_t '+name+'(');a=shclean.rfind('/*@',0,i);z=shclean.index('*/',a)+2
 if shclean[z:i].strip():a=i
 shclean=shclean[:a]+'/* Actual helper body is analyzed. */\n'+shclean[i:]
assert v.verify.tokens(sh)==v.verify.tokens(shclean);(view/'core/socket.h').write_text(shclean);(view/'core/net.h').write_text((r/'core/net.h').read_text().replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"'))
profileh=view/'profile.h';profileh.write_text('#include "'+str(view/'core/net.h')+'"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_transport.h')+'"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED\n#error Recorded TLS-enabled profile required\n#endif\n')
s=(r/'core/socket.c').read_text();prefix=s[:s.index('//Default socket message')];prefix=prefix.replace('#include "core/socket.h"','#include "'+str(view/'core/socket.h')+'"');parts=[]
for name in helpers:
 f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
helper=view/'socket_helpers.c';helper.write_text(prefix+'\n'.join(parts)+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(helper)+'"\n#undef TRACE_LEVEL\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]='core/socket.c' if name in helpers else source;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'helper_header_contracts_removed':helpers})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
def call(ctx,ptr,out):return fn+'('+ctx+(','+ptr+',port' if establish else ','+ptr+',size,'+out+',flags')+')'
body='size_t size=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);uint_t flags=Frama_C_unsigned_int_interval(0,4294967295U);uint16_t port=(uint16_t)Frama_C_unsigned_int_interval(0,65535);\n'
for i in range(4):
 body+='{ModbusClientConnection c;char data;IpAddr addr;size_t n;c.socket=NULL;'
 if not establish:body+='c.tlsContext=NULL;'
 body+='error_t e='+call('&c',('NULL' if i%2 else '&addr') if establish else ('NULL' if i%2 else '&data'),'NULL' if i<2 else '&n')+';\n'+ass('case_'+str(i),['e==ERROR_INVALID_PARAMETER',r'!\initialized(&c.state) && !\initialized(&c.responseAduLen)',r'!\initialized(&data) && !\initialized(&addr)']+([r'!\initialized(&c.tlsContext)'] if establish else [r'!\initialized(&n)' if i<2 else r'n==0 && \initialized(&n)']))+'}\n'
body+='{static const ModbusClientConnection c={.socket=NULL,.tlsContext=NULL};char data;IpAddr addr;size_t n;error_t e='+call('(ModbusClientConnection*)&c','&addr' if establish else '&data','&n')+';\n'+ass('readonly',['e==ERROR_INVALID_PARAMETER']+([] if establish else ['n==0']))+'}\n'
if not establish:
 body+='{ModbusClientConnection c;c.socket=NULL;c.tlsContext=NULL;error_t e='+call('&c','&c.requestAduLen','&c.requestAduLen')+';\n'+ass('alias',['e==ERROR_INVALID_PARAMETER',r'c.requestAduLen==0 && \initialized(&c.requestAduLen)',r'!\initialized(&c.responseAduLen)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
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
