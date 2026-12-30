import pathlib,sys,shlex,json,subprocess,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
import argparse
p=argparse.ArgumentParser(description='Native actual setter/SUBSCRIBE packet-ID controls.');p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=w/'control.c';src.write_text('''#include "mqtt/mqtt_client.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
 const uint16_t old_ids[] = {0,1,2,65535};
 const uint16_t requested_ids[] = {1,2,17,65535};
 for (unsigned i=0;i<4;i++) for(unsigned j=0;j<4;j++) {
  MqttClientContext context;
  context.packetId=old_ids[i];
  error_t error=mqttClientSetPacketId(&context,requested_ids[j]);
  assert(error==NO_ERROR);
  unsigned stored=context.packetId;
  assert(stored==(old_ids[i]>1 ? requested_ids[j]-1U : 65535U));
  error=mqttClientFormatSubscribe(&context,"a",MQTT_QOS_LEVEL_0);
  assert(error==NO_ERROR);
  assert(context.packetLen==8 && context.packet[0]==0x82 && context.packet[1]==6);
  unsigned emitted=((unsigned)context.packet[2]<<8)|context.packet[3];
  assert(emitted==context.packetId);
  assert(emitted==(old_ids[i]>1 ? requested_ids[j] : 1U));
  printf("old=%u requested=%u stored=%u emitted=%u matches_request=%u\\n",(unsigned)old_ids[i],(unsigned)requested_ids[j],stored,emitted,(unsigned)(emitted==requested_ids[j]));
 }
 return 0;
}
''')
cmdfile=run/'mqtt__mqtt_client.c/native-command.txt';a=shlex.split(cmdfile.read_text());a.remove('-fsyntax-only');a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-O0','-g','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-o',str(w/'control')];extra={src,cmdfile,run/'mqtt__mqtt_client.c/config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);v.command_run(a,w,'native-build');v.command_run([str(w/'control')],w,'native-run');after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after;lines=(w/'native-run.log').read_text();assert len(lines.splitlines())==16 and lines.count('matches_request=0')==6;v.write_json(w/'result.json',{'inputs_unchanged':True,'native_cases':16,'mismatches_to_requested_next_id':6,'scope':'Actual setter and actual SUBSCRIBE formatter plus actual serializer/endian bodies; native finite counterexample and positive controls, not a universal proof.'});print(lines)
