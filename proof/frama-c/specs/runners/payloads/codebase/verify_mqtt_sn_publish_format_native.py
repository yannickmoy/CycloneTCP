"""Original PUBLISH/Header/swap bodies with independent wire/frame oracle and ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';src=w/'entry.c'
src.write_text(r'''#include <assert.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include "mqtt_sn/mqtt_sn_message.h"
_Static_assert(MQTT_SN_MAX_MSG_SIZE==1024 && sizeof(MqttSnFlags)==1 && sizeof(MqttSnPublish)==5,"Pinned native profile");
_Static_assert(MQTT_SN_NORMAL_TOPIC_ID==0 && MQTT_SN_PREDEFINED_TOPIC_ID==1 && MQTT_SN_SHORT_TOPIC_NAME==2,"Pinned topic encoding");
typedef struct { unsigned char pre[8]; MqttSnMessage m; unsigned char post[8]; } Box;
static unsigned long cases;
static void check(unsigned raw,uint16_t msgId,uint16_t topicId,int mode,size_t sn,size_t n,unsigned a,unsigned b){
 Box box,expected;unsigned char source[2049],saved[2049],data[1016],dsaved[1016];memset(&box,0xCC,sizeof box);box.m.pos=SIZE_MAX-123;box.m.length=SIZE_MAX;
 for(size_t i=0;i<sizeof(box.m.buffer);i++)box.m.buffer[i]=(i*29+raw)&255;
 for(size_t i=0;i<sizeof source;i++)source[i]=1+(i*17+raw)%255;
 for(size_t i=0;i<sizeof data;i++)data[i]=(i*19+raw)&255;
 source[sn]=0;if(a){source[0]=a;source[1]=b;source[2]=0;}
 memcpy(saved,source,sizeof source);memcpy(dsaved,data,sizeof data);memcpy(&expected,&box,sizeof box);MqttSnFlags flags;flags.all=raw;const char *name=mode==0?(char*)source:mode==1?NULL:(char*)source+sizeof source;
 unsigned t=raw&3;int accepted=t<=1||(t==2&&mode==0&&sn==2);const uint8_t *dp=accepted?(n?data:data+sizeof data):NULL;size_t dl=accepted?n:SIZE_MAX;
 error_t e=mqttSnFormatPublish(&box.m,flags,msgId,topicId,name,dp,dl);
 if(!accepted){expected.m.buffer[0]=raw;expected.m.buffer[3]=msgId/256;expected.m.buffer[4]=msgId%256;assert(e==ERROR_INVALID_PARAMETER);}
 else{
  size_t payload=5+n,h=payload+2<255?2:4,total=payload+h;expected.m.buffer[0]=h==2?total:1;if(h==4){expected.m.buffer[1]=total/256;expected.m.buffer[2]=total%256;}
  expected.m.buffer[h-1]=MQTT_SN_MSG_TYPE_PUBLISH;expected.m.buffer[h]=raw;expected.m.buffer[h+3]=msgId/256;expected.m.buffer[h+4]=msgId%256;
  if(t<=1){expected.m.buffer[h+1]=topicId/256;expected.m.buffer[h+2]=topicId%256;}else {expected.m.buffer[h+1]=source[0];expected.m.buffer[h+2]=source[1];}
  for(size_t i=0;i<n;i++)expected.m.buffer[h+5+i]=data[i];expected.m.buffer[total]=0;expected.m.length=total;assert(e==NO_ERROR);
 }
 assert(memcmp(&box,&expected,sizeof box)==0);assert(memcmp(source,saved,sizeof source)==0);assert(memcmp(data,dsaved,sizeof data)==0);cases++;
}
int main(void){
 for(size_t n=0;n<=1015;n++)for(unsigned raw=0;raw<256;raw++)if((raw&3)!=3)check(raw,(uint16_t)(n*31+raw),(uint16_t)~n,(raw&3)==2?0:2,2,n,0,0);
 const size_t lens[]={0,1,247,248,249,1015};for(unsigned x=0;x<65536;x++)for(unsigned j=0;j<6;j++)check((x&252)|(j%3),(uint16_t)~x,x,j%3==2?0:1,2,lens[j],0,0);
 for(unsigned a=1;a<256;a++)for(unsigned b=1;b<256;b++)check(((a^b)&252)|2,(a<<8)|b,0,0,2,(a+b)%1016,a,b);
 const size_t bad[]={0,1,3,1017,2048};for(unsigned k=0;k<64;k++)for(unsigned j=0;j<5;j++)check(k*4+2,0x5AA5,0,0,bad[j],0,0,0);
 for(unsigned x=0;x<65536;x++){check((x&252)|2,x,0,1,0,0,0,0);check((x&252)|3,x,0,2,0,0,0,0);}
 assert(cases==784705);printf("total=%lu\n",cases);return 0;}
''')
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h',src};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 exe=w/'native.bin';cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,'compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,'undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/'undefined.log').read_text());v.command_run([str(exe)],w,'run',timeout=180);assert (w/'run.log').read_text().strip()=='total=784705';v.write_json(w/'result.json',{'all_passed':True,'total_source_cases':784705,'cases':{'payload_lengths_and_flags':195072,'paired_identifiers':393216,'short_nonzero_byte_pairs':65025,'invalid_short_lengths':320,'null_or_reserved_rejections':131072},'actual_header_swap_bodies':True,'helper_replacements':False,'scope':'Every admitted payload length and accepted flag encoding; every nonzero short-name byte pair; every uint16 identifier under paired patterns; rejected NULL payload with SIZE_MAX; unused one-past topic pointers and one-past zero payload pointers. Independent wire oracle and complete message/canary/source frames, including preserved metadata and topic-ID bytes on errors. Source cases, not guaranteed runtime calls or all Cartesian inputs.'});print('784705 scoped native source cases pass',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
