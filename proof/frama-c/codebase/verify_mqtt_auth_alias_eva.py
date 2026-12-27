"""Check the alias counterexample with actual bodies and explicit precondition assertions."""
import argparse,pathlib,json,sys,re,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();view=d/'view';fn='mqttClientSetAuthInfo'
for p in (parent/'view').rglob('*.[ch]'):
 dst=view/p.relative_to(parent/'view');dst.parent.mkdir(parents=True,exist_ok=True);old=p.read_text();s=old
 if p.name in ['mqtt_client.c','mqtt_client.h']:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
  if p.suffix=='.c':
   f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S);s=s[:f['body_start']]+body+s[f['end']:]
 if p.name=='strcpy.c':s=re.sub(r'/\*@.*?\*/','',s,flags=re.S)
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace(str(parent/'view'),str(view));dst.write_text(s)
entry=d/'entry.c';body='MqttClientContext context;char user[]="UUUUUUUUUUUUUUUU";\n'+''.join('context.settings.clientId['+str(k)+"]='P';\n" for k in range(17,24))+"context.settings.username[0]=0;context.settings.willMessage.topic[0]='Z';\nchar *pass=(char*)&context+offsetof(MqttClientContext,settings.username)-7;\n"
preds=[r'valid_read_string(&user[0])',r'\initialized(user+(0 .. strlen(&user[0])))',r'valid_read_string(pass)',r'\initialized(pass+(0 .. strlen(pass)))',r'\valid(context.settings.username+(0 .. strlen(&user[0])))',r'\valid(context.settings.password+(0 .. strlen(pass)))',r'\separated(context.settings.username+(0 .. strlen(&user[0])),user+(0 .. strlen(&user[0])))',r'\separated(context.settings.password+(0 .. strlen(pass)),pass+(0 .. strlen(pass)))']
for i,pred in enumerate(preds):body+='/*@ assert other_precondition_'+str(i)+': '+pred+'; */\n'
body+=r'''/*@ assert initial_lengths: strlen(&user[0])==16 && strlen(pass)==7; */
/*@ assert excluded_by_source_stability: !\separated(context.settings.username+(0 .. strlen(&user[0])),pass+(0 .. strlen(pass))); */
error_t error=mqttClientSetAuthInfo(&context,user,pass);
/*@ assert returns_success: error==NO_ERROR; */
/*@ assert password_grew: strlen(&context.settings.password[0])==23; */
/*@ assert will_topic_clobbered: context.settings.willMessage.topic[0]==0; */
/*@ assert deliberately_false: \false; */
'''
entry.write_text('#include "'+str(view/'mqtt/mqtt_client.c')+'"\n#include <stddef.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
a=json.loads((parent/'eva/command.json').read_text());a=[str(entry) if x==str(parent/'entry.c') else x.replace(str(parent/'view'),str(view)).replace(str(parent/'eva'),str(d)) for x in a];i=a.index('-then',a.index('-eva'));a[i:i]=['-eva-min-loop-unroll','40','-eva-slevel','100'];extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{pathlib.Path(__file__),entry,parent/'eva/command.json'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 v.command_run(a,d,timeout=120);rows=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/'properties.json',rows);asserts=[x for x in rows if x['property kind']=='user assertion' and x['property']!=r'\false'];print(collections.Counter((x['property kind'],x['status']) for x in rows),flush=True);print([(x['status'],x['property']) for x in asserts],flush=True);v.write_json(d/'result.json',{'assertions':asserts,'all_claims_valid':all(x['status']=='Valid' for x in asserts),'actual_target_and_model_copy_bodies':True,'target_contract_and_copy_hints_omitted':True})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
