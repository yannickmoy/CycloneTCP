"""Platform-specific object-representation diagnostic for SUBACK's third-byte separation guard."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client_packet.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static int accepted(unsigned x){return x==0||x==1||x==2||x==128;}
int main(void){
 assert(sizeof(size_t)==8);size_t one=1;assert(*(unsigned char*)&one==1);
 assert(offsetof(MqttClientContext,packetPos)>=513);
 unsigned calls=0,changed_acceptance=0,changed_success_code=0;
 for(size_t n=0;n<512;n++){
  MqttClientContext c,expected;memset(&c,0xa5,sizeof c);
  c.packet=(uint8_t*)&c+offsetof(MqttClientContext,packetPos)-2-n;
  c.packetPos=n;c.packetLen=n+3;c.callbacks.subAckCallback=NULL;c.packetType=MQTT_PACKET_TYPE_SUBSCRIBE;
  c.packetId=(unsigned)c.packet[n]*256+c.packet[n+1];c.state=MQTT_CLIENT_STATE_CONNECTING;c.subAckReturnCode=99;
  unsigned entry_code=c.packet[n+2],decoded_code=(n+2)%256;
  assert(c.packet+n+2==(uint8_t*)&c.packetPos);assert(entry_code==n%256);
  memcpy(&expected,&c,sizeof c);expected.packetPos=n+3;
  if(accepted(decoded_code)){expected.state=MQTT_CLIENT_STATE_PACKET_RECEIVED;expected.subAckReturnCode=decoded_code;}
  int result=mqttClientProcessSubAck(&c,0,MQTT_QOS_LEVEL_0,0,SIZE_MAX);
  assert(result==(accepted(decoded_code)?NO_ERROR:ERROR_INVALID_PACKET));assert(!memcmp(&c,&expected,sizeof c));
  changed_acceptance+=accepted(entry_code)!=accepted(decoded_code);
  changed_success_code+=accepted(entry_code)&&accepted(decoded_code)&&entry_code!=decoded_code;
  if(n<3||n==126||n==128||n==254||n==255||n==256)printf("pos=%zu entry=%u decoded=%u result=%d stored=%u\n",n,entry_code,decoded_code,result,c.subAckReturnCode);
  calls++;
 }
 printf("calls=%u; changed_acceptance=%u; changed_success_code=%u; little-endian GCC object-representation diagnostic passed\n",calls,changed_acceptance,changed_success_code);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client_packet.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(calls|changed_acceptance|changed_success_code)=(\d+);',(w/'run.log').read_text())};assert counts==dict(calls=512,changed_acceptance=12,changed_success_code=2);v.write_json(w/'result.json',dict(**counts,scope='GCC x86_64 little-endian object representation',outside_candidate_separation=True,arbitrary_alias_proof=False));print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
