"""Original fixed MQTT-SN formatters and helpers with independent byte/frame oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';src=w/'entry.c'
src.write_text(r'''#include <assert.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include "mqtt_sn/mqtt_sn_message.h"
_Static_assert(MQTT_SN_MAX_MSG_SIZE==1024 && sizeof(MqttSnReturnCode)==4,"Pinned native profile");
_Static_assert(sizeof(MqttSnSearchGw)==1 && sizeof(MqttSnRegAck)==5 && sizeof(MqttSnPubAck)==5 && sizeof(MqttSnPubRec)==2 && sizeof(MqttSnPubRel)==2 && sizeof(MqttSnPubComp)==2,"Pinned packed sizes");
typedef struct { unsigned char pre[8]; MqttSnMessage m; unsigned char post[8]; } Box;
static unsigned long cases;
static void check(unsigned which,uint16_t msgId,uint16_t topicId,uint32_t code,unsigned raw){
 Box box,expected;memset(&box,0xCC,sizeof box);box.m.pos=SIZE_MAX-123;box.m.length=SIZE_MAX;
 for(size_t i=0;i<sizeof(box.m.buffer);i++)box.m.buffer[i]=(i*29+raw)&255;memcpy(&expected,&box,sizeof box);error_t e;
 switch(which){case 0:e=mqttSnFormatSearchGw(&box.m,raw);break;case 1:e=mqttSnFormatRegAck(&box.m,msgId,topicId,(MqttSnReturnCode)code);break;case 2:e=mqttSnFormatPubAck(&box.m,msgId,topicId,(MqttSnReturnCode)code);break;case 3:e=mqttSnFormatPubRec(&box.m,msgId);break;case 4:e=mqttSnFormatPubRel(&box.m,msgId);break;default:e=mqttSnFormatPubComp(&box.m,msgId);break;}
 const unsigned types[]={MQTT_SN_MSG_TYPE_SEARCHGW,MQTT_SN_MSG_TYPE_REGACK,MQTT_SN_MSG_TYPE_PUBACK,MQTT_SN_MSG_TYPE_PUBREC,MQTT_SN_MSG_TYPE_PUBREL,MQTT_SN_MSG_TYPE_PUBCOMP};size_t total=which==0?3:which<=2?7:4;expected.m.buffer[0]=total;expected.m.buffer[1]=types[which];
 if(which==0)expected.m.buffer[2]=0;
 else if(which<=2){expected.m.buffer[2]=topicId/256;expected.m.buffer[3]=topicId%256;expected.m.buffer[4]=msgId/256;expected.m.buffer[5]=msgId%256;expected.m.buffer[6]=(uint8_t)code;}
 else {expected.m.buffer[2]=msgId/256;expected.m.buffer[3]=msgId%256;}
 expected.m.buffer[total]=0;expected.m.length=total;assert(e==NO_ERROR);assert(memcmp(&box,&expected,sizeof box)==0);cases++;
}
int main(void){
 for(unsigned x=0;x<256;x++)check(0,0,0,0,x);
 for(unsigned which=1;which<=5;which++)for(unsigned x=0;x<65536;x++)for(unsigned k=0;k<4;k++)check(which,x,(uint16_t)~x,((uint32_t)x<<16)|((~x)&65535),(x+k*67)&255);
 const uint32_t codes[]={0,1,2,3,255,256,0x7fffffff,0x80000000,0xffffffff};for(unsigned which=1;which<=2;which++)for(unsigned j=0;j<9;j++)for(unsigned x=0;x<256;x++)check(which,x*257,(uint16_t)~(x*257),codes[j],x);
 assert(cases==1315584);printf("total=%lu\n",cases);return 0;}
''')
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h',src};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 exe=w/'native.bin';cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,'compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,'undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/'undefined.log').read_text());v.command_run([str(exe)],w,'run',timeout=180);assert (w/'run.log').read_text().strip()=='total=1315584';v.write_json(w/'result.json',{'all_passed':True,'total_source_cases':1315584,'cases':{'SearchGw':256,'RegAck':264448,'PubAck':264448,'PubRec':262144,'PubRel':262144,'PubComp':262144},'actual_header_swap_bodies':True,'helper_replacements':False,'scope':'Every radius byte, all uint16 message identifiers under four patterns, complementary topic IDs, paired 32-bit return-code encodings and nine code boundaries. SEARCHGW writes zero regardless of radius. Independent wire oracle and complete message/canary frames. Paired coverage, not all Cartesian inputs; source cases, not guaranteed runtime calls.'});print('1315584 scoped native source cases pass',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
