"""Check pre-callback pointer accesses and actual-fixture argument forwarding; arbitrary callback behavior stays unspecified."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClientWebSocketTlsInitCallback';source='mqtt/mqtt_client_transport.c';profile=run/'mqtt__mqtt_client_transport.c';target=profile/fn;cp='((MqttClientContext*)webSocket->tlsInitParam)';cb=cp+'->callbacks.tlsInitCallback';req=[r'\valid_read(&webSocket->tlsInitParam) && \initialized(&webSocket->tlsInitParam)',r'\object_pointer('+cp+')',r'\valid_read(&'+cb+r') && \initialized(&'+cb+')',r'\valid_function('+cb+')',r'tlsContext==\null || \object_pointer(tlsContext)'];req.append(r'\object_pointer((const char*)webSocket->tlsInitParam)');spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \false;'+'\n'+r' exits \true;'+'\n // Application callback effects and return behavior are unspecified.\n*/\n'
for rel in [source,'mqtt/mqtt_client_transport.h']:
 old=(r/rel).read_text();s=old
 if 'error_t '+fn+'(' in old:
  i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt/mqtt_client_transport.h"','#include "'+str(view/'mqtt/mqtt_client_transport.h')+'"');(view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_transport.h')+'"\n')
sources=[source];helpers=[];native={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=source;old=subprocess.check_output(a);a[-1]=str(view/source);new=subprocess.check_output(a);assert old==new;native[source]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',native);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_CLIENT_TLS_SUPPORT ENABLED' in macros and '#define MQTT_CLIENT_WS_SUPPORT ENABLED' in macros
fixture=view/'fixture.c';fixture.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client.h"
MqttClientContext *seenContext;
TlsContext *seenTls;
unsigned calls;
error_t nextResult;
/*@
 requires \initialized(&calls) && \initialized(&nextResult);
 requires context==\null || \object_pointer(context);
 requires tlsContext==\null || \object_pointer(tlsContext);
 terminates \true;
 exits \false;
 assigns seenContext \from context;
 assigns seenTls \from tlsContext;
 assigns calls \from calls;
 assigns \result \from nextResult;
 ensures seenContext==context && seenTls==tlsContext;
 ensures calls==(unsigned)(\old(calls)+1);
 ensures \result==\old(nextResult);
*/
error_t fixtureRecord(MqttClientContext *context,TlsContext *tlsContext){seenContext=context;seenTls=tlsContext;calls++;return nextResult;}
''');extras=[fixture]
def asserts(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+s+'; */\n' for i,s in enumerate(terms))
body=''
for case in ['null','object','alias']:
 body+='{static const MqttClientContext c={.callbacks={.tlsInitCallback=fixtureRecord}};WebSocket ws;TlsContext tls;ws.tlsInitParam=(void*)&c;seenContext=NULL;seenTls=NULL;calls=0;nextResult=(error_t)Frama_C_unsigned_int_interval(0,4294967295U);error_t expected=nextResult;TlsContext *arg='+('NULL' if case=='null' else '&tls' if case=='object' else '(TlsContext*)&c')+';error_t e='+fn+'(&ws,arg);'+asserts('forward_'+case,['e==expected','calls==1','seenContext==(MqttClientContext*)&c','seenTls==arg','ws.tlsInitParam==(void*)&c','c.state==0','c.callbacks.tlsInitCallback==fixtureRecord',r'!\initialized(&ws.state)',r'!\initialized(&tls)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(view/source)+'"\n#include "'+str(fixture)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-fct')+1]=fn+',fixtureRecord';a[a.index('-rte-initialized')+1]=fn+',fixtureRecord';a+=['-wp-alias-vars','seenContext,seenTls,calls,nextResult','-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn+',fixtureRecord';ev[ev.index('-rte-initialized')+1]=fn+',fixtureRecord';i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
for src in [view/x for x in sources[1:]]+extras:a.insert(a.index('-then'),str(src))
a[a.index('-then'):a.index('-then')]=['-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-generated-spec-mode','safe']
ev=['-no-lib-entry' if x=='-lib-entry' else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',fixtureRecord,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'fixtureRecord','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.loads((w/mode/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
