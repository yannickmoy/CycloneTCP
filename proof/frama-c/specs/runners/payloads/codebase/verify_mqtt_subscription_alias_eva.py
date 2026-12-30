"""Check concrete ordered topic aliases using the original formatter/helper bodies, without target contracts."""
import argparse,pathlib,json,sys,re,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--function',choices=['Subscribe','Unsubscribe'],required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();view=d/'view';fn='mqttClientFormat'+args.function;sub=args.function=='Subscribe'
for p in (parent/'view').rglob('*.[ch]'):
 dst=view/p.relative_to(parent/'view');dst.parent.mkdir(parents=True,exist_ok=True);old=p.read_text();s=old
 if p.name in ['mqtt_client_packet.c','mqtt_client_packet.h']:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
  if p.suffix=='.c':
   f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace(str(parent/'view'),str(view));dst.write_text(s)
body='';count=0
for ident in [0,254,255,256,65534,65535]:
 nex=1 if ident==65535 else ident+1
 for pos,n in [(0,0),(2,2),(3,1),(7,1),(7,2),(8,0),(8,1)]:
  tag=str(ident)+'_'+str(pos)+'_'+str(n);body+='{MqttClientContext c;c.packetId='+str(ident)+';'+''.join('c.buffer['+str(pos+k)+']='+str(65+k)+';' for k in range(n))+'c.buffer['+str(pos+n)+']=0;error_t error='+fn+'(&c,(const char*)c.buffer+'+str(pos)+(',MQTT_QOS_LEVEL_2' if sub else '')+');\n'
  vals=[0 if pos+k==7 else n if pos+k==8 else 65+k for k in range(n)];body+='/*@ assert alias_'+tag+': error==NO_ERROR && c.packetId=='+str(nex)+' && c.buffer[5]=='+str(nex//256)+' && c.buffer[6]=='+str(nex%256)+''.join(' && c.buffer['+str(9+k)+']=='+str(val) for k,val in enumerate(vals))+'; */\n'
  body+='/*@ assert packet_'+tag+': c.packet==c.buffer+3 && c.packetLen=='+str(n+(7 if sub else 6))+' && c.buffer[3]=='+str(130 if sub else 162)+' && c.buffer[4]=='+str(n+(5 if sub else 4))+' && c.buffer[7]==0 && c.buffer[8]=='+str(n)+(' && c.buffer['+str(9+n)+']==2' if sub else '')+r' && !\initialized(&c.packetPos) && !\initialized(&c.state); */'+'\n}\n';count+=2
# Metadata object representation is a separate, platform-pinned diagnostic.
for ident in [0,1,254,255,256,257,32767,32768,65280,65534,65535]:
 nex=1 if ident==65535 else ident+1;data=[nex%256,nex//256,0];n=data.index(0);tag=str(ident)
 body+='{MqttClientContext c;c.packetId='+str(ident)+';c.subAckReturnCode=0;error_t error='+fn+'(&c,(const char*)&c.packetId'+(',MQTT_QOS_LEVEL_2' if sub else '')+');\n'
 body+='/*@ assert metadata_'+tag+': error==NO_ERROR && c.packetId=='+str(nex)+' && c.buffer[8]=='+str(n)+''.join(' && c.buffer['+str(9+k)+']=='+str(data[k]) for k in range(n))+'; */\n}\n';count+=1
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=d/'entry.c';entry.write_text('#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
a=json.loads((parent/'eva/command.json').read_text());a=[str(entry) if x==str(parent/'entry.c') else x.replace(str(parent/'view'),str(view)).replace(str(parent/'eva'),str(d)) for x in a]
extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{pathlib.Path(__file__),entry,parent/'eva/command.json'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 v.command_run(a,d,timeout=180);rows=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/'properties.json',rows);asserts=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion' and x['property']!=r'\false'];print(collections.Counter((x['property kind'],x['status']) for x in rows),flush=True);assert len(asserts)==count and all(x['status']=='Valid' for x in asserts);v.write_json(d/'result.json',{'assertions':asserts,'all_claims_valid':True,'actual_target_helper_bodies':True,'target_contract_and_hints_omitted':True,'metadata_alias_scope':'Pinned x86_64 little-endian object representation, outside candidate separation'})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
