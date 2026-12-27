"""Original CONNECT/Header/swap bodies with independent wire/frame oracles."""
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
static void check(size_t n,uint16_t duration,uint8_t flagByte,unsigned pattern){
 Box box,expected;unsigned char source[1017],saved[1017];memset(&box,0xCC,sizeof box);box.m.pos=SIZE_MAX-123;box.m.length=SIZE_MAX;
 for(size_t i=0;i<sizeof(box.m.buffer);i++)box.m.buffer[i]=(i*29+pattern)&255;
 for(size_t i=0;i<sizeof source;i++)source[i]=1+(i*17+pattern)%255;source[n]=0;
 memcpy(saved,source,sizeof source);memcpy(&expected,&box,sizeof box);MqttSnFlags flags;flags.all=flagByte;error_t e=mqttSnFormatConnect(&box.m,flags,duration,(char*)source);
 size_t h=n+6<255?2:4,total=n+4+h;expected.m.buffer[0]=h==2?total:1;if(h==4){expected.m.buffer[1]=total/256;expected.m.buffer[2]=total%256;}
 expected.m.buffer[h-1]=MQTT_SN_MSG_TYPE_CONNECT;expected.m.buffer[h]=flagByte;expected.m.buffer[h+1]=MQTT_SN_PROTOCOL_ID;expected.m.buffer[h+2]=duration/256;expected.m.buffer[h+3]=duration%256;
 for(size_t i=0;i<n;i++)expected.m.buffer[h+4+i]=source[i];expected.m.buffer[total]=0;expected.m.length=total;
 assert(e==NO_ERROR);assert(memcmp(&box,&expected,sizeof box)==0);assert(memcmp(source,saved,sizeof source)==0);
}
int main(void){const size_t lens[]={0,1,2,248,249,250,255,1016};for(unsigned x=0;x<65536;x++)for(unsigned j=0;j<8;j++)check(lens[j],x,(uint8_t)(x+j),x+j);for(size_t n=0;n<=1016;n++)for(unsigned p=0;p<256;p++)check(n,0xA55A,p,p);puts("duration_patterns=524288 strings=260352 total=784640");return 0;}
''')
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h',src};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 exe=w/'native.bin';cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,'compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,'undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/'undefined.log').read_text());v.command_run([str(exe)],w,'run',timeout=180);assert (w/'run.log').read_text().strip()=='duration_patterns=524288 strings=260352 total=784640';v.write_json(w/'result.json',{'all_passed':True,'duration_pattern_cases':524288,'string_pattern_cases':260352,'total_source_cases':784640,'actual_header_swap_bodies':True,'helper_replacements':False,'scope':'Every uint16 duration at eight identifier lengths with varying flag bytes, plus every admitted identifier length under all 256 flag bytes and nonzero-byte patterns. Independent wire oracle and complete message/canary/source frames. Source-case counts; O2 may optimize runtime calls. Duration/flag coverage is paired, not every Cartesian combination.'});print('784640 scoped native source cases pass',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
