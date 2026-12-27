"""Read-only original receive fixtures for complete and header-error paths."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_packet.c';src=profile/'native-command.txt';jobs=[];extra={pathlib.Path(__file__),run/'run-inputs.json',src,profile/'config/net_config.h'}
cases=[(p,0,0) for p in [0,2,3,2147483648,4294967295]]+[(p,l,pos) for p in [0,1,2,3,4294967295] for l,pos in [(1,1),(1,18446744073709551615),(2,2),(2,18446744073709551615),(18446744073709551615,18446744073709551615)]]
for protocol,length,pos in cases:
 d=w/(str(protocol)+'-'+str(length)+'-'+str(pos));d.mkdir();c=d/'control.c';initializer='{.settings={.transportProtocol=(MqttTransportProtocol)'+str(protocol)+'U},.packetLen='+str(length)+'ULL,.packetPos='+str(pos)+'ULL}';body='static const MqttClientContext c='+initializer+';assert(mqttClientReceivePacket((MqttClientContext*)&c)=='+('NO_ERROR' if length else 'ERROR_INVALID_PROTOCOL')+');static const MqttClientContext expected='+initializer+';assert(memcmp(&c,&expected,sizeof(c))==0);'
 c.write_text('#include "mqtt/mqtt_client_packet.c"\n#include "mqtt/mqtt_client_transport.c"\n#include <assert.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];jobs.append((protocol,length,pos,d,a));extra.add(c)
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for protocol,length,pos,d,a in jobs:
  row={'protocol':protocol,'length':length,'position':pos}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');v.command_run(['nm','-u',str(d/'control')],d,'undefined');assert not re.search(r'\b(mqtt|socket|tls|webSocket|osGetSystemTime)',(d/'undefined.log').read_text());row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(protocol,length,pos,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'original_target_bodies':True,'helper_replacements':False,'scope':'30 read-only source fixtures with whole-frame comparisons: five header errors and 25 complete receives. O3/LTO can eliminate calls; not retained runtime call counts.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
