"""Investigate original MQTT initialization and resource-free cleanup with actual TLS memory helper bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--mode',choices=['init','deinit'],required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);init=args.mode=='init';fn='mqttClientInit' if init else 'mqttClientDeinit';source='mqtt/mqtt_client.c';profile=run/'mqtt__mqtt_client.c';target=profile/fn;proto='context->settings.transportProtocol';cfg=(profile/'config/net_config.h').read_text();assert '#define MQTT_CLIENT_TLS_SUPPORT ENABLED' in cfg and '#define MQTT_CLIENT_WS_SUPPORT ENABLED' not in cfg
req=[r'context!=\null ==> \valid(context)',r'context!=\null ==> \valid((unsigned char*)context+(0..sizeof(*context)-1))']
if not init:
 req += [r'context!=\null ==> \initialized(&'+proto+')',r'context!=\null && ('+proto+'==1 || '+proto+r'==2) ==> \initialized(&context->socket) && context->socket==\null',r'context!=\null && '+proto+r'==2 ==> \initialized(&context->tlsContext) && context->tlsContext==\null']
 for field in ['ticket','ticketAlpn','serverName']:req+=[r'context!=\null ==> \initialized(&context->tlsSession.'+field+') && context->tlsSession.'+field+r'==\null']
clauses=r' behavior null_context: assumes context==\null;'+'\n'+(r' assigns \result \from indirect:context; ensures \result==ERROR_INVALID_PARAMETER;' if init else r' assigns \nothing;')+'\n'+r' behavior context: assumes context!=\null;'+'\n'+r' assigns *context,((unsigned char*)context)[0..sizeof(*context)-1] \from indirect:context;'+'\n'
if init:
 clauses+=r' assigns \result \from indirect:context;'+'\n'+r' ensures \result==NO_ERROR;'+'\n'
 for field,value in [('settings.version','MQTT_VERSION_3_1_1'),('settings.transportProtocol','MQTT_TRANSPORT_PROTOCOL_TCP'),('settings.keepAlive','MQTT_CLIENT_DEFAULT_KEEP_ALIVE'),('settings.timeout','MQTT_CLIENT_DEFAULT_TIMEOUT'),('state','MQTT_CLIENT_STATE_DISCONNECTED'),('packetId','0')]:clauses+=' ensures context->'+field+'=='+value+r' && \initialized(&context->'+field+');\n'
else:clauses+=r' ensures \forall integer i; 0<=i<sizeof(*context) ==> ((unsigned char*)context)[i]==0;'+'\n'
clauses+=r' ensures \initialized((unsigned char*)context+(0..sizeof(*context)-1));'+'\n complete behaviors;\n disjoint behaviors;\n'
spec='/*@\n'+''.join(' requires '+x+';\n' for x in req)+r' terminates \true;'+'\n'+r' exits \false;'+'\n'+clauses+'*/\n'
def replace_spec(s,name,replacement):
 m=re.search(r'\b(?:error_t|void) '+name+r'\(',s);assert m;i=m.start();a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();return s[:a]+replacement+s[i:]
rels=['mqtt/'+n+ext for n in ['mqtt_client','mqtt_client_transport'] for ext in ['.c','.h']]
for rel in rels:
 old=(r/rel).read_text();s=old
 if re.search(r'\b(?:error_t|void) '+fn+r'\(',s):s=replace_spec(s,fn,spec)
 if not init and re.search(r'\bvoid mqttClientCloseConnection\(',s):s=replace_spec(s,'mqttClientCloseConnection','')
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client','mqtt_client_transport']:s=s.replace('#include "mqtt/'+h+'.h"','#include "'+str(view/'mqtt'/(h+'.h'))+'"')
 (view/rel).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n'+''.join('#include "'+str(view/'mqtt'/(h+'.h'))+'"\n' for h in ['mqtt_client','mqtt_client_transport']))
tlsfn='tlsInitSessionState' if init else 'tlsFreeSessionState';tlsfile=r.parent/'CycloneSSL/tls/tls.c';tlstext=tlsfile.read_text();f=next(x for x in inventory.definitions(tlstext) if x['name']==tlsfn);signature=('error_t ' if init else 'void ')+tlsfn+'(TlsSessionState *session)\n{';original=signature+tlstext[f['body_start']:f['end']];helper=view/'tls_session.c';helper.write_text('#include "core/net.h"\n#include "tls/tls.h"\n'+original+'\n');assert v.verify.tokens(original[original.index('{')+1:])==v.verify.tokens(tlstext[f['body_start']:f['end']]);v.write_json(w/'extracted-body.json',{'source':str(tlsfile),'function':tlsfn,'source_sha256':v.digest(tlsfile),'exact_body_tokens':True,'helper_sha256':v.digest(helper)})
sources=[source]+([] if init else ['mqtt/mqtt_client_transport.c']);extras=[helper]+([] if init else [r.parent/'CycloneCRYPTO/core/crypto_mem.c']);helpers=[tlsfn]+([] if init else ['mqttClientCloseConnection','cryptoZeroizeMem']);native={}
for rel in sources:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=rel;old=subprocess.check_output(a);a[-1]=str(view/rel);new=subprocess.check_output(a);assert old==new;native[rel]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',native)
def asserts(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+s+'; */\n' for i,s in enumerate(terms))
body=('error_t error=mqttClientInit(NULL);'+asserts('null',['error==ERROR_INVALID_PARAMETER'])) if init else 'mqttClientDeinit(NULL);\n'
if init:
 body+='{MqttClientContext c;error=mqttClientInit(&c);'+asserts('init',['error==NO_ERROR','c.settings.version==MQTT_VERSION_3_1_1','c.settings.transportProtocol==MQTT_TRANSPORT_PROTOCOL_TCP','c.settings.keepAlive==MQTT_CLIENT_DEFAULT_KEEP_ALIVE','c.settings.timeout==MQTT_CLIENT_DEFAULT_TIMEOUT','c.state==0','c.packetId==0',r'\initialized((unsigned char*)&c+(0..sizeof(c)-1))','c.socket==NULL','c.tlsContext==NULL','c.tlsSession.ticket==NULL','c.tlsSession.ticketAlpn==NULL','c.tlsSession.serverName==NULL'])+'}\n'
else:
 for lo,hi in [(0,0),(1,1),(2,2),(3,2147483647),(2147483648,4294967295)]:
  body+='{MqttClientContext c;c.settings.transportProtocol=(MqttTransportProtocol)Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);'
  if lo in [1,2]:body+='c.socket=NULL;'
  if lo==2:body+='c.tlsContext=NULL;'
  body+='c.tlsSession.ticket=NULL;c.tlsSession.ticketAlpn=NULL;c.tlsSession.serverName=NULL;mqttClientDeinit(&c);'+asserts('deinit_'+str(lo),[r'\forall integer i; 0<=i<sizeof(c) ==> ((unsigned char*)&c)[i]==0',r'\initialized((unsigned char*)&c+(0..sizeof(c)-1))','c.settings.transportProtocol==0','c.socket==NULL','c.tlsContext==NULL','c.state==0','c.packetId==0'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text(''.join('#include "'+str(view/src)+'"\n' for src in sources)+''.join('#include "'+str(src)+'"\n' for src in extras)+'#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
for src in [view/x for x in sources[1:]]+extras:a.insert(a.index('-then'),str(src))
a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.loads((w/mode/'report.json').read_text());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
