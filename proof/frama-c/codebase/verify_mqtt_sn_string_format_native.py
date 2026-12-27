"""Original MQTT-SN string formatters, full byte/frame oracle and empty alias cases."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';src=w/'entry.c'
src.write_text(r'''#include <assert.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include "mqtt_sn/mqtt_sn_message.h"
_Static_assert(MQTT_SN_MAX_MSG_SIZE==1024,"Pinned native profile");
typedef struct { unsigned char pre[8]; MqttSnMessage m; unsigned char post[8]; } Box;
static void oracle(Box *expected,const unsigned char *source,size_t n,unsigned flags,unsigned kind){
 size_t pn=(kind==0||n==0)?n:n+1,h=pn+2<255?2:4,total=pn+h;
 if(kind&&n)expected->m.buffer[h]=flags;
 for(size_t i=0;i<n;i++)expected->m.buffer[h+(kind!=0)+i]=source[i];
 expected->m.buffer[0]=h==2?total:1;if(h==4){expected->m.buffer[1]=total/256;expected->m.buffer[2]=total%256;}
 expected->m.buffer[h-1]=kind==0?MQTT_SN_MSG_TYPE_PINGREQ:kind==1?MQTT_SN_MSG_TYPE_WILLTOPIC:MQTT_SN_MSG_TYPE_WILLTOPICUPD;
 expected->m.buffer[total]=0;expected->m.length=total;
}
static error_t call(MqttSnMessage *m,const char *s,unsigned flags,unsigned kind){MqttSnFlags f;f.all=flags;return kind==0?mqttSnFormatPingReq(m,s):kind==1?mqttSnFormatWillTopic(m,f,s):mqttSnFormatWillTopicUpd(m,f,s);}
static void check(size_t n,unsigned flags,unsigned kind){
 Box box,expected;unsigned char source[1021],saved[1021];memset(&box,0xCC,sizeof box);box.m.pos=SIZE_MAX-123;box.m.length=SIZE_MAX;
 for(size_t i=0;i<sizeof(box.m.buffer);i++)box.m.buffer[i]=(i*29+flags)&255;
 for(size_t i=0;i<sizeof source;i++)source[i]=1+(i*17+flags)%255;source[n]=0;
 memcpy(saved,source,sizeof source);memcpy(&expected,&box,sizeof box);error_t e=call(&box.m,(char*)source,flags,kind);oracle(&expected,source,n,flags,kind);
 assert(e==NO_ERROR);assert(memcmp(&box,&expected,sizeof box)==0);assert(memcmp(source,saved,sizeof source)==0);
}
static void alias(size_t offset,unsigned flags,unsigned kind){
 Box box,expected;memset(&box,0xA5,sizeof box);box.m.pos=SIZE_MAX;box.m.length=SIZE_MAX;box.m.buffer[offset]=0;memcpy(&expected,&box,sizeof box);
 error_t e=call(&box.m,(char*)&box.m.buffer[offset],flags,kind);oracle(&expected,NULL,0,flags,kind);assert(e==NO_ERROR);assert(memcmp(&box,&expected,sizeof box)==0);
}
int main(void){for(size_t n=0;n<=1020;n++)for(unsigned p=0;p<256;p++)check(n,p,0);for(unsigned kind=1;kind<=2;kind++){for(size_t n=0;n<=1019;n++)for(unsigned p=0;p<256;p++)check(n,p,kind);for(size_t off=0;off<=1024;off++)for(unsigned p=0;p<256;p++)alias(off,p,kind);}puts("pingreq=261376 willtopic=261120 willtopicupd=261120 aliases=524800 total=1308416");return 0;}
''')
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h',src};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 exe=w/'native.bin';cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,'compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,'undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/'undefined.log').read_text());v.command_run([str(exe)],w,'run',timeout=180);assert (w/'run.log').read_text().strip()=='pingreq=261376 willtopic=261120 willtopicupd=261120 aliases=524800 total=1308416';v.write_json(w/'result.json',{'all_passed':True,'pingreq_source_cases':261376,'willtopic_source_cases':261120,'willtopicupd_source_cases':261120,'empty_alias_source_cases':524800,'total_source_cases':1308416,'actual_header_swap_bodies':True,'helper_replacements':False,'scope':'Every admitted length, all 256 flag bytes and varying nonzero string bytes including signed-char high values. Empty Will topics alias every offset in the message buffer. Independent wire oracle and complete message/canary/source frames. Source-case counts; O2 may optimize runtime calls.'});print('1308416 scoped native source cases pass',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
