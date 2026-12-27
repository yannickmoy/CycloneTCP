"""Investigate MQTT client identifier copying with unchanged libc models."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['general','rejected'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt_sn').mkdir(parents=True);fn='mqttSnClientSetIdentifier';profile=run/'mqtt_sn__mqtt_sn_client.c';target=profile/fn
spec=r'''/*@
 requires context!=\null && clientId!=\null ==> valid_read_string(clientId);
 requires context!=\null && clientId!=\null ==> \initialized(clientId+(0 .. strlen(clientId)));
 requires context!=\null && clientId!=\null && strlen(clientId)<=MQTT_SN_CLIENT_MAX_ID_LEN ==> \valid(context->clientId+(0 .. strlen(clientId)));
 requires context!=\null && clientId!=\null && strlen(clientId)<=MQTT_SN_CLIENT_MAX_ID_LEN ==> \separated(context->clientId+(0 .. strlen(clientId)),clientId+(0 .. strlen(clientId)));
 terminates \true;
 exits \false;
 behavior null_parameter:
  assumes context==\null || clientId==\null;
  assigns \result \from indirect:context,indirect:clientId;
  ensures \result==ERROR_INVALID_PARAMETER;
 behavior too_long:
  assumes context!=\null && clientId!=\null;
  assumes strlen(clientId)>MQTT_SN_CLIENT_MAX_ID_LEN;
  assigns \result \from indirect:context,indirect:clientId,indirect:clientId[0 .. strlen(clientId)];
  ensures \result==ERROR_INVALID_LENGTH;
 behavior copied:
  assumes context!=\null && clientId!=\null;
  assumes strlen(clientId)<=MQTT_SN_CLIENT_MAX_ID_LEN;
  assigns \result \from indirect:context,indirect:clientId,indirect:clientId[0 .. strlen(clientId)];
  assigns context->clientId[0 .. strlen(clientId)] \from clientId[0 .. strlen(clientId)],indirect:clientId,indirect:context,indirect:clientId[0 .. strlen(clientId)];
  ensures \result==NO_ERROR;
  ensures strcmp(&context->clientId[0],clientId)==0;
  ensures strlen(&context->clientId[0])==\old(strlen(clientId));
  ensures \initialized(context->clientId+(0 .. \old(strlen(clientId))));
 complete behaviors;
 disjoint behaviors;
*/
'''
if args.scope=='rejected':spec=spec.replace(' terminates',r' requires context==\null || clientId==\null || strlen(clientId)>MQTT_SN_CLIENT_MAX_ID_LEN;'+'\n terminates')
for file in ['mqtt_sn/mqtt_sn_client.c','mqtt_sn/mqtt_sn_client.h']:
 old=(r/file).read_text();s=old;i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2
 if s[end:i].strip():
  assert file.endswith('.h');start=i
 s=s[:start]+spec+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt_sn/mqtt_sn_client.h"','#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"');(view/file).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "'+str(view/'mqtt_sn/mqtt_sn_client.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='mqtt_sn/mqtt_sn_client.c';old=subprocess.check_output(a);a[-1]=str(view/'mqtt_sn/mqtt_sn_client.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_SN_CLIENT_SUPPORT ENABLED' in macros and '#define MQTT_SN_CLIENT_MAX_ID_LEN 23' in macros
entry=w/'entry.c';body=''
lengths=list(range(25))+[64] if args.scope=='general' else [24,64]
for n in lengths:
 text=''.join(chr(65+i%26) for i in range(n));body+=' { MqttSnClientContext context; char source[]='+json.dumps(text)+';\nerror_t error=mqttSnClientSetIdentifier(&context,source);\n'
 body+='/*@ assert result_'+str(n)+': error=='+('NO_ERROR' if n<=23 else 'ERROR_INVALID_LENGTH')+'; */\n'
 if n<=23:
  body+='/*@ assert contents_'+str(n)+': '+' && '.join('context.clientId['+str(i)+']=='+str(ord(text[i]) if i<n else 0) for i in range(n+1))+'; */\n'
  body+='/*@ assert initialized_'+str(n)+r': \initialized(context.clientId+(0 .. '+str(n)+')); */\n'
 body+='}\n'
body+=r'''{
 char byte='X'; error_t a=mqttSnClientSetIdentifier(NULL,&byte);
 /*@ assert null_context: a==ERROR_INVALID_PARAMETER; */
 MqttSnClientContext context; error_t z=mqttSnClientSetIdentifier(&context,NULL);
 /*@ assert null_source: z==ERROR_INVALID_PARAMETER; */
 error_t both=mqttSnClientSetIdentifier(NULL,NULL);
 /*@ assert both_null: both==ERROR_INVALID_PARAMETER; */
 }
 /*@ assert deliberately_false: \false; */
'''
entry.write_text('#include "'+str(view/'mqtt_sn/mqtt_sn_client.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt_sn/mqtt_sn_client.c')]=str(view/'mqtt_sn/mqtt_sn_client.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
if '-wp-model' in a:
 i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
if '-wp-model' in ev:
 i=ev.index('-wp-model');del ev[i:i+2]
assert a.count('-wp-model')==1
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
