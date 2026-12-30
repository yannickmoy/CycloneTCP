"""Original SUBSCRIBE/UNSUBSCRIBE/Header/swap bodies with independent wire/frame oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';src=w/'entry.c'
src.write_text(r'''#include <assert.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include "mqtt_sn/mqtt_sn_message.h"
_Static_assert(MQTT_SN_MAX_MSG_SIZE==1024 && sizeof(MqttSnFlags)==1 && sizeof(MqttSnSubscribe)==3 && sizeof(MqttSnUnsubscribe)==3,"Pinned native profile");
_Static_assert(MQTT_SN_NORMAL_TOPIC_NAME==0 && MQTT_SN_PREDEFINED_TOPIC_ID==1 && MQTT_SN_SHORT_TOPIC_NAME==2,"Pinned topic encoding");
typedef struct { unsigned char pre[8]; MqttSnMessage m; unsigned char post[8]; } Box;
static void check(unsigned which,unsigned raw,uint16_t msgId,uint16_t topicId,int mode,size_t n,unsigned a,unsigned b){
 Box box,expected;unsigned char source[2049],saved[2049];memset(&box,0xCC,sizeof box);box.m.pos=SIZE_MAX-123;box.m.length=SIZE_MAX;
 for(size_t i=0;i<sizeof(box.m.buffer);i++)box.m.buffer[i]=(i*29+raw)&255;
 for(size_t i=0;i<sizeof source;i++)source[i]=1+(i*17+raw)%255;
 source[n]=0;if(a){source[0]=a;source[1]=b;source[2]=0;}
 memcpy(saved,source,sizeof source);memcpy(&expected,&box,sizeof box);MqttSnFlags flags;flags.all=raw;const char *name=mode==0?(char*)source:mode==1?NULL:(char*)source+sizeof source;
 error_t e=which?mqttSnFormatUnsubscribe(&box.m,flags,msgId,topicId,name):mqttSnFormatSubscribe(&box.m,flags,msgId,topicId,name);
 unsigned t=raw&3;int accepted=t==1||(mode==0&&(t==0||(t==2&&n==2)));
 if(!accepted){expected.m.buffer[0]=raw;expected.m.buffer[1]=msgId/256;expected.m.buffer[2]=msgId%256;assert(e==ERROR_INVALID_PARAMETER);}
 else{
  size_t payload=t==1?5:3+n,h=payload+2<255?2:4,total=payload+h;expected.m.buffer[0]=h==2?total:1;if(h==4){expected.m.buffer[1]=total/256;expected.m.buffer[2]=total%256;}
  expected.m.buffer[h-1]=which?MQTT_SN_MSG_TYPE_UNSUBSCRIBE:MQTT_SN_MSG_TYPE_SUBSCRIBE;expected.m.buffer[h]=raw;expected.m.buffer[h+1]=msgId/256;expected.m.buffer[h+2]=msgId%256;
  if(t==1){expected.m.buffer[h+3]=topicId/256;expected.m.buffer[h+4]=topicId%256;}else for(size_t i=0;i<n;i++)expected.m.buffer[h+3+i]=source[i];
  expected.m.buffer[total]=0;expected.m.length=total;assert(e==NO_ERROR);
 }
 assert(memcmp(&box,&expected,sizeof box)==0);assert(memcmp(source,saved,sizeof source)==0);
}
int main(void){for(unsigned which=0;which<2;which++){
 for(size_t n=0;n<=1017;n++)for(unsigned k=0;k<64;k++)check(which,k*4,(uint16_t)(n*31+k),0xA55A,0,n,0,0);
 const size_t lens[]={0,1,2,3,1017,2048};for(unsigned k=0;k<64;k++)for(unsigned j=0;j<6;j++)check(which,k*4+2,0x5AA5,0,0,lens[j],0,0);
 for(unsigned a=1;a<256;a++)for(unsigned b=1;b<256;b++)check(which,((a^b)&252)|2,(a<<8)|b,0,0,2,a,b);
 for(unsigned x=0;x<65536;x++){check(which,(x&252)|1,(uint16_t)~x,x,1,0,0,0);check(which,((x>>8)&252)|1,x,0xA55A,2,0,0,0);for(unsigned t=0;t<4;t++)if(t!=1)check(which,(x&252)|t,x,(uint16_t)~x,1,0,0,0);}
 for(unsigned k=0;k<64;k++)check(which,k*4+3,k*1024,0,2,0,0,0);
 }puts("per_function=458305 total=916610");return 0;}
''')
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h',src};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 exe=w/'native.bin';cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,'compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,'undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/'undefined.log').read_text());v.command_run([str(exe)],w,'run',timeout=180);assert (w/'run.log').read_text().strip()=='per_function=458305 total=916610';v.write_json(w/'result.json',{'all_passed':True,'per_function_source_cases':458305,'total_source_cases':916610,'cases_per_function':{'normal_names':65152,'short_lengths':384,'short_nonzero_byte_pairs':65025,'predefined_identifiers':131072,'null_rejections':196608,'reserved_one_past':64},'actual_header_swap_bodies':True,'helper_replacements':False,'scope':'Every admitted normal length and upper flag encoding; every nonzero short-name byte pair; every uint16 identifier under paired patterns; NULL and one-past unused pointers; short invalid lengths up to2048. Independent wire oracle and complete message/canary/source frames, including preserved metadata on errors. Source cases, not guaranteed runtime calls or all Cartesian inputs.'});print('916610 scoped native source cases pass',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
