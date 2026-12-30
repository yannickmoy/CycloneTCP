"""Investigate ordered MQTT authentication copies with explicit source stability."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['general','rejected'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mqtt').mkdir(parents=True);fn='mqttClientSetAuthInfo';profile=run/'mqtt__mqtt_client.c';target=profile/fn
spec='/*@\n requires context!=\\null && username!=\\null && password!=\\null ==> valid_read_string(username);\n requires context!=\\null && username!=\\null && password!=\\null ==> \\initialized(username+(0 .. strlen(username)));\n requires context!=\\null && username!=\\null && password!=\\null && strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN ==> valid_read_string(password);\n requires context!=\\null && username!=\\null && password!=\\null && strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN ==> \\initialized(password+(0 .. strlen(password)));\n requires context!=\\null && username!=\\null && password!=\\null && strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN && strlen(password)<=MQTT_CLIENT_MAX_PASSWORD_LEN ==> \\valid(context->settings.username+(0 .. strlen(username)));\n requires context!=\\null && username!=\\null && password!=\\null && strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN && strlen(password)<=MQTT_CLIENT_MAX_PASSWORD_LEN ==> \\valid(context->settings.password+(0 .. strlen(password)));\n requires context!=\\null && username!=\\null && password!=\\null && strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN && strlen(password)<=MQTT_CLIENT_MAX_PASSWORD_LEN ==> \\separated(context->settings.username+(0 .. strlen(username)),username+(0 .. strlen(username)));\n requires preserve_password_source: context!=\\null && username!=\\null && password!=\\null && strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN && strlen(password)<=MQTT_CLIENT_MAX_PASSWORD_LEN ==> \\separated(context->settings.username+(0 .. strlen(username)),password+(0 .. strlen(password)));\n requires context!=\\null && username!=\\null && password!=\\null && strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN && strlen(password)<=MQTT_CLIENT_MAX_PASSWORD_LEN ==> \\separated(context->settings.password+(0 .. strlen(password)),password+(0 .. strlen(password)));\n terminates \\true;\n exits \\false;\n behavior null_parameter:\n  assumes context==\\null || username==\\null || password==\\null;\n  assigns \\result \\from indirect:context,indirect:username,indirect:password;\n  ensures \\result==ERROR_INVALID_PARAMETER;\n behavior username_long:\n  assumes context!=\\null && username!=\\null && password!=\\null;\n  assumes strlen(username)>MQTT_CLIENT_MAX_USERNAME_LEN;\n  assigns \\result \\from indirect:context,indirect:username,indirect:password,indirect:username[0 .. strlen(username)];\n  ensures \\result==ERROR_INVALID_LENGTH;\n behavior password_long:\n  assumes context!=\\null && username!=\\null && password!=\\null;\n  assumes strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN && strlen(password)>MQTT_CLIENT_MAX_PASSWORD_LEN;\n  assigns \\result \\from indirect:context,indirect:username,indirect:password,indirect:username[0 .. strlen(username)],indirect:password[0 .. strlen(password)];\n  ensures \\result==ERROR_INVALID_LENGTH;\n behavior copied:\n  assumes context!=\\null && username!=\\null && password!=\\null;\n  assumes strlen(username)<=MQTT_CLIENT_MAX_USERNAME_LEN && strlen(password)<=MQTT_CLIENT_MAX_PASSWORD_LEN;\n  assigns \\result \\from indirect:context,indirect:username,indirect:password,indirect:username[0 .. strlen(username)],indirect:password[0 .. strlen(password)];\n  assigns context->settings.username[0 .. strlen(username)] \\from username[0 .. strlen(username)],indirect:context,indirect:username,indirect:password,indirect:username[0 .. strlen(username)],indirect:password[0 .. strlen(password)];\n  assigns context->settings.password[0 .. strlen(password)] \\from password[0 .. strlen(password)],indirect:context,indirect:username,indirect:password,indirect:username[0 .. strlen(username)],indirect:password[0 .. strlen(password)];\n  ensures \\result==NO_ERROR;\n  ensures strlen(&context->settings.username[0])==\\old(strlen(username));\n  ensures strlen(&context->settings.password[0])==\\old(strlen(password));\n  ensures \\initialized(context->settings.username+(0 .. \\old(strlen(username))));\n  ensures \\initialized(context->settings.password+(0 .. \\old(strlen(password))));\n  ensures \\forall integer k;0<=k<=\\old(strlen(username)) ==> context->settings.username[k]==\\old(username[k]);\n  ensures \\forall integer k;0<=k<=\\old(strlen(password)) ==> context->settings.password[k]==\\old(password[k]);\n complete behaviors;\n disjoint behaviors;\n*/\n'
if args.scope=='rejected':spec=spec.replace(' terminates',r' requires context==\null || username==\null || password==\null || strlen(username)>MQTT_CLIENT_MAX_USERNAME_LEN || strlen(password)>MQTT_CLIENT_MAX_PASSWORD_LEN;'+'\n terminates')
for file in ['mqtt/mqtt_client.c','mqtt/mqtt_client.h']:
 old=(r/file).read_text();s=old;i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+s[i:];
 if file.endswith('.c'):
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];point='   //Save password';assert body.count(point)==1
  hints=r"""   /*@ assert password_bytes_stable: \forall integer k;0<=k<=\at(strlen(password),Pre) ==> password[k]==\at(password[k],Pre); */
   /*@ assert password_initialized_stable: \initialized(password+(0 .. \at(strlen(password),Pre))); */
   /*@ assert password_readable_stable: \valid_read(password+(0 .. \at(strlen(password),Pre))); */
   /*@ assert password_end_stable: password[\at(strlen(password),Pre)]==0; */
   /*@ assert password_prefix_stable: \forall integer k;0<=k<\at(strlen(password),Pre) ==> password[k]!=0; */
   /*@ assert password_length_stable: strlen(password)==\at(strlen(password),Pre); */
   /*@ assert first_copy_bytes: \forall integer k;0<=k<=\at(strlen(username),Pre) ==> context->settings.username[k]==\at(username[k],Pre); */
   /*@ assert first_copy_length: strlen(&context->settings.username[0])==\at(strlen(username),Pre); */
   /*@ assert first_copy_initialized: \initialized(context->settings.username+(0 .. \at(strlen(username),Pre))); */
"""
  body=body.replace(point,hints+point)
  ending=r"""\n   /*@ assert final_user_bytes: \forall integer k;0<=k<=\at(strlen(username),Pre) ==> context->settings.username[k]==\at(username[k],Pre); */
   /*@ assert final_user_end: context->settings.username[\at(strlen(username),Pre)]==0; */
   /*@ assert final_user_prefix: \forall integer k;0<=k<\at(strlen(username),Pre) ==> context->settings.username[k]!=0; */
   /*@ assert final_user_length: strlen(&context->settings.username[0])==\at(strlen(username),Pre); */
"""
  ending=ending.replace('\\n','\n');call='   osStrcpy(context->settings.password, password);';assert body.count(call)==1;body=body.replace(call,call+ending);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mqtt/mqtt_client.h"','#include "'+str(view/'mqtt/mqtt_client.h')+'"');(view/file).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "'+str(view/'mqtt/mqtt_client.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='mqtt/mqtt_client.c';old=subprocess.check_output(a);a[-1]=str(view/'mqtt/mqtt_client.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MQTT_CLIENT_SUPPORT ENABLED' in macros and '#define MQTT_CLIENT_MAX_USERNAME_LEN 16' in macros and '#define MQTT_CLIENT_MAX_PASSWORD_LEN 16' in macros
entry=w/'entry.c';body=''
cases=[(n,16-n) for n in range(17)]+[(0,0),(16,16),(17,0),(0,17),(64,0),(0,64)] if args.scope=='general' else [(17,0),(0,17),(64,0),(0,64)]
for index,(n,m) in enumerate(cases):
 u='U'*n;p='P'*m;success=n<=16 and m<=16;body+=' { MqttClientContext context; char user[]='+json.dumps(u)+';char pass[]='+json.dumps(p)+';\nerror_t error=mqttClientSetAuthInfo(&context,user,pass);\n'
 body+='/*@ assert result_'+str(index)+': error=='+('NO_ERROR' if success else 'ERROR_INVALID_LENGTH')+'; */\n'
 if success:
  body+='/*@ assert user_'+str(index)+': '+' && '.join('context.settings.username['+str(k)+']=='+str(85 if k<n else 0) for k in range(n+1))+'; */\n'
  body+='/*@ assert pass_'+str(index)+': '+' && '.join('context.settings.password['+str(k)+']=='+str(80 if k<m else 0) for k in range(m+1))+'; */\n'
  body+='/*@ assert initialized_'+str(index)+r': \initialized(context.settings.username+(0 .. '+str(n)+r')) && \initialized(context.settings.password+(0 .. '+str(m)+')); */\n'
 body+='}\n'
for mask in range(7):
 body+='{MqttClientContext context;char user=85,pass=80;error_t error=mqttClientSetAuthInfo('+('&context' if mask&1 else 'NULL')+','+('&user' if mask&2 else 'NULL')+','+('&pass' if mask&4 else 'NULL')+');\n/*@ assert null_'+str(mask)+': error==ERROR_INVALID_PARAMETER; */}\n'
body+=r'''{
 MqttClientContext context;char user[]="UUUUUUUUUUUUUUUUU";char pass=80;
 error_t error=mqttClientSetAuthInfo(&context,user,&pass);
 /*@ assert username_rejects_before_password_read: error==ERROR_INVALID_LENGTH; */
 }
'''
if args.scope=='general':body+=r'''{
 MqttClientContext context;char pass[]="NEXT";
 context.settings.password[0]='O';context.settings.password[1]='L';context.settings.password[2]='D';context.settings.password[3]=0;
 error_t error=mqttClientSetAuthInfo(&context,context.settings.password,pass);
 /*@ assert ordered_alias: error==NO_ERROR && context.settings.username[0]=='O' && context.settings.username[1]=='L' && context.settings.username[2]=='D' && context.settings.username[3]==0 && context.settings.password[0]=='N' && context.settings.password[1]=='E' && context.settings.password[2]=='X' && context.settings.password[3]=='T' && context.settings.password[4]==0; */
 }
 {
 MqttClientContext context;char both[]="SAME";
 error_t error=mqttClientSetAuthInfo(&context,both,both);
 /*@ assert shared_sources: error==NO_ERROR && context.settings.username[0]=='S' && context.settings.password[0]=='S' && context.settings.username[4]==0 && context.settings.password[4]==0; */
 }
'''
body+=r' /*@ assert deliberately_false: \false; */'+'\n'
entry.write_text('#include "'+str(view/'mqtt/mqtt_client.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mqtt/mqtt_client.c')]=str(view/'mqtt/mqtt_client.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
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
