"""Fixed original-source receive cases, avoiding compiler loss of protocol specialization across fixture loops."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_packet.c';src=profile/'native-command.txt';jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json',src,profile/'config/net_config.h'}
cases=[(p,l,pos) for p in [0,2,3,2147483648,4294967295] for l,pos in [(0,0),(1,0),(2,1),(3,2),(18446744073709551615,16),(1,1),(2,16),(18446744073709551615,18446744073709551615)]]+[(1,1,1)]
for protocol,length,pos in cases:
 d=w/(str(protocol)+'-'+str(length)+'-'+str(pos));d.mkdir();c=d/'control.c';body='uint8_t bytes[16];memset(bytes,0x5a,sizeof(bytes));'
 if protocol==1:body+='static const MqttClientContext c={.packetLen=1,.packetPos=1};'
 else:body+='MqttClientContext c;memset(&c,0xa5,sizeof(c));c.packet=bytes;c.packetPos='+str(pos)+'ULL;c.packetLen='+str(length)+'ULL;c.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U;'
 body+='assert(mqttClientReceivePacket((MqttClientContext*)&c)=='+('NO_ERROR' if length and pos>=length else 'ERROR_INVALID_PROTOCOL')+');'
 if protocol==1:body+='assert(c.packetPos==1&&c.packetLen==1);'
 else:body+='MqttClientContext expected;memset(&expected,0xa5,sizeof(expected));expected.packet=bytes;expected.packetPos='+str(pos)+'ULL;expected.packetLen='+str(length)+'ULL;expected.settings.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U;assert(memcmp(&c,&expected,sizeof(c))==0);'
 body+='for(unsigned i=0;i<16;i++)assert(bytes[i]==0x5a);'
 c.write_text('#include "mqtt/mqtt_client_packet.c"\n#include "mqtt/mqtt_client_transport.c"\n#include <assert.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((protocol,length,pos,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for protocol,length,pos,d,a in jobs:
  row={'protocol':protocol,'length':length,'position':pos}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|socket|tls|webSocket|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(protocol,length,pos,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'original_target_bodies':True,'helper_replacements':False,'scope':'41 fixed source fixtures including read-only complete receive, one-past-end error data pointer and SIZE_MAX lengths/positions. Complete context-byte frames for writable fixtures and packet-byte preservation. O3/LTO can eliminate calls; not retained runtime call counts.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
