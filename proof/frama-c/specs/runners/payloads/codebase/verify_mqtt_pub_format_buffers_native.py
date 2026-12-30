"""Check configurable MQTT buffers 1..7 and1024 with original formatter bodies."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt__mqtt_client_packet.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static MqttClientContext c,expected;static const MqttClientContext ro={0};
static error_t call(MqttClientContext *p,unsigned which,uint16_t id){switch(which){case 0:return mqttClientFormatPubAck(p,id);case 1:return mqttClientFormatPubRec(p,id);case 2:return mqttClientFormatPubRel(p,id);default:return mqttClientFormatPubComp(p,id);}}
int main(void){
 unsigned long frames=0,partial=0,readonly=0;
 for(uint32_t id=0;id<65536;id++)for(unsigned which=0;which<4;which++){
  memset(&c,id%256,sizeof c);memcpy(&expected,&c,sizeof c);
#if MQTT_CLIENT_BUFFER_SIZE<7
  assert(call(&c,which,id)==ERROR_BUFFER_OVERFLOW);assert(!memcmp(&c,&expected,sizeof c));frames++;
  assert(call((MqttClientContext*)&ro,which,id)==ERROR_BUFFER_OVERFLOW);readonly++;
  MqttClientContext fresh;assert(call(&fresh,which,id)==ERROR_BUFFER_OVERFLOW);partial++;
#else
  const unsigned char flags[]={0x40,0x50,0x62,0x70};expected.buffer[3]=flags[which];expected.buffer[4]=2;expected.buffer[5]=id/256;expected.buffer[6]=id%256;expected.packet=c.buffer+3;expected.packetLen=4;
  assert(call(&c,which,id)==NO_ERROR);assert(!memcmp(&c,&expected,sizeof c));frames++;
  MqttClientContext fresh;assert(call(&fresh,which,id)==NO_ERROR);assert(fresh.packet==fresh.buffer+3&&fresh.packetLen==4&&fresh.buffer[3]==flags[which]&&fresh.buffer[4]==2&&fresh.buffer[5]==id/256&&fresh.buffer[6]==id%256);partial++;
#endif
 }
 printf("size=%d; frames=%lu; partial=%lu; readonly=%lu; profile boundary checks passed\n",MQTT_CLIENT_BUFFER_SIZE,frames,partial,readonly);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 results={}
 for size in [1,2,3,4,5,6,7,1024]:
  out=w/str(size);out.mkdir();a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a[1:1]=['-DMQTT_CLIENT_BUFFER_SIZE='+str(size)];a+=['mqtt/mqtt_client_packet.c','mqtt/mqtt_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');counts={k:int(n) for k,n in re.findall(r'(size|frames|partial|readonly)=(\d+);',(out/'run.log').read_text())};assert len(counts)==4 and counts['size']==size;results[str(size)]=counts;print(counts,flush=True)
 v.write_json(w/'result.json',{'profiles':results,'actual_source_bodies':True,'omitted_definitions':[]})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
