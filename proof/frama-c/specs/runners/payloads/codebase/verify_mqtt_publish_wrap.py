"""Concrete fragmented-PUBLISH length wrapping through original formatter bodies; no transport calls."""
import argparse,pathlib,json,sys,re,shlex,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();run=args.run.resolve();d=args.out.resolve();d.mkdir();view=d/'view';fn='mqttClientFormatPublish'
for rel in ['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_packet.h','mqtt/mqtt_client_misc.c','mqtt/mqtt_client_misc.h']:
 dst=view/rel;dst.parent.mkdir(parents=True,exist_ok=True);old=(r/rel).read_text();s=old
 for name in ([fn] if 'packet.' in rel else ['mqttSerializeString','mqttSerializeShort','mqttSerializeData','mqttSerializeHeader']):
  i=s.index('error_t '+name+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 if rel=='mqtt/mqtt_client_misc.c':
  f=next(x for x in inventory.definitions(s) if x['name']=='mqttSerializeHeader');body=s[f['body_start']:f['end']];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S);s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in ['mqtt_client_packet.h','mqtt_client_misc.h']:s=s.replace('#include "mqtt/'+h+'"','#include "'+str(view/'mqtt'/h)+'"')
 dst.write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mqtt/mqtt_client.h"\n#include "'+str(view/'mqtt/mqtt_client_packet.h')+'"\n#include "'+str(view/'mqtt/mqtt_client_misc.h')+'"\n')
body='';assertions=0;wrapcases=0
for n in [1,122,123]:
 for qos in [0,1,2]:
  base=n+2+(2 if qos else 0)
  for ident in [0,65535]:
   nex=(1 if ident==65535 else ident+1) if qos else ident
   for case,payloadlen in enumerate([2**64-1,2**64-base,268435456-base,268435455-base]):
    rem=(base+payloadlen)%(2**64);success=rem<268435456;wrapped=base+payloadlen>=2**64;tag=f'{n}_{qos}_{ident}_{case}';width=1 if rem<128 else 2 if rem<16384 else 3 if rem<2097152 else 4;start=4-width
    body+='{MqttClientContext c={0};MqttPublishInfo p={0};uint8_t fragment=90;c.packetId='+str(ident)+';p.topicName='+json.dumps('A'*n)+';p.qos='+str(qos)+';p.payload=&fragment;p.payloadLen='+str(payloadlen)+'ULL;p.fragLen=1;error_t error='+fn+'(&c,&p);\n'
    checks=[('status',f'error=='+('NO_ERROR' if success else 'ERROR_INVALID_LENGTH')+f' && c.packetId=={nex} && fragment==90'),('prefix',f'c.buffer[5]=={n//256} && c.buffer[6]=={n%256} && c.buffer[7]==65 && c.buffer[{6+n}]==65')]
    if success:
     vals=[];vrem=rem
     for k in range(width):digit=vrem%128;vrem//=128;vals.append(digit+(128 if vrem else 0))
     checks.append(('header',f'c.packet==c.buffer+{start} && c.packetLen=={base+5-start} && c.payloadPos==0 && c.fragPos==0 && c.buffer[{start}]=={48+2*qos}'+''.join(f' && c.buffer[{start+1+k}]=={x}' for k,x in enumerate(vals))))
    else:checks.append(('partial',f'c.packetLen=={base} && c.packet==0 && c.payloadPos==0 && c.fragPos==0 && c.buffer[0]==0 && c.buffer[1]==0 && c.buffer[2]==0 && c.buffer[3]==0 && c.buffer[4]==0'))
    for name,check in checks:body+='/*@ assert '+name+'_'+tag+': '+check+'; */\n#ifndef __FRAMAC__\nassert('+check+');\n#endif\n';assertions+=1
    body+='}\n';wrapcases+=wrapped
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=d/'entry.c';entry.write_text('#include "'+str(view/'mqtt/mqtt_client_packet.c')+'"\n#ifndef __FRAMAC__\n#include <assert.h>\n#endif\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n#ifndef __FRAMAC__\nint main(void){proofEvaGeneratedEntry();return 0;}\n#endif\n')
a=json.loads((parent/'eva/command.json').read_text());a=[str(entry) if x==str(parent/'entry.c') else x.replace(str(parent/'view'),str(view)).replace(str(parent/'eva'),str(d)) for x in a];a[a.index('-inline-calls')+1]='mqttSerializeString,mqttSerializeShort,mqttSerializeData,mqttSerializeHeader';src=run/'mqtt__mqtt_client_packet.c/native-command.txt';extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{src,pathlib.Path(__file__),entry,parent/'eva/command.json'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 cc=shlex.split(src.read_text());cc.remove('-fsyntax-only');cc[-1]=str(entry);cc+=[str(view/'mqtt/mqtt_client_misc.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(cc,d,'compile');v.command_run([str(d/'control')],d,'native');v.command_run(a,d,timeout=180);rows=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/'properties.json',rows);ca=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion' and x['property']!=r'\false'];print(collections.Counter((x['property kind'],x['status']) for x in rows),flush=True);assert len(ca)==assertions and all(x['status']=='Valid' for x in ca);v.write_json(d/'result.json',{'assertions':ca,'cases':72,'wrap_cases':wrapcases,'native_and_eva_passed':True,'actual_bodies':True,'target_and_helper_contracts_removed':True,'diagnostic':'size_t addition before header length check wraps to a small accepted value; payload pointer valid for one declared fragment; transport behavior not exercised'})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
