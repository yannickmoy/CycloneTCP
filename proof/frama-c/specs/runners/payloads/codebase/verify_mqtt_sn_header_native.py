"""Original MQTT-SN header parser with independent wire decoding and complete byte frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mqtt_sn__mqtt_sn_message.c';native=profile/'native-command.txt';src=w/'header.c';src.write_text(r'''#include <assert.h>
#include <string.h>
#include <stdint.h>
#include <stdio.h>
#include "mqtt_sn/mqtt_sn_message.h"
typedef struct { unsigned char pre[8]; MqttSnMsgType value; unsigned char post[8]; } Output;
static void check(unsigned first,unsigned high,unsigned low,unsigned msgtype,size_t available,size_t *count){
 MqttSnMessage m,expected;Output out,expectedout;memset(&m,first^high^low,sizeof m);m.length=available;m.pos=SIZE_MAX-123;m.buffer[0]=first;m.buffer[1]=high;m.buffer[2]=low;m.buffer[3]=msgtype;memcpy(&expected,&m,sizeof m);memset(&out,0xA5,sizeof out);memcpy(&expectedout,&out,sizeof out);
 const size_t h=first==1?4:2;const size_t wire=first==1?256U*high+low:first;const int ok=available>=h && wire>=h && wire<=available;
 error_t e=mqttSnParseHeader(&m,&out.value);
 if(ok){expected.length=wire;expected.pos=h;expectedout.value=(MqttSnMsgType)(first==1?msgtype:high);}
 assert(e==(ok?NO_ERROR:ERROR_INVALID_LENGTH));assert(memcmp(&m,&expected,sizeof m)==0);assert(memcmp(&out,&expectedout,sizeof out)==0);(*count)++;
}
int main(void){
 size_t count=0;const size_t lengths[]={0,1,2,3,4,255,1025,SIZE_MAX};
 for(unsigned len=0;len<=65535;len++)for(unsigned i=0;i<8;i++)check(1,len>>8,len&255,(len^0x5A)&255,lengths[i],&count);
 for(unsigned first=0;first<256;first++)for(unsigned type=0;type<256;type++)for(unsigned i=0;i<8;i++)check(first,type,0xA5,0x5A,lengths[i],&count);
 printf("cases=%zu\n",count);return 0;
}
''');extra={src,pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);exe=w/'header.bin';cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,'compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,'undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/'undefined.log').read_text());v.command_run([str(exe)],w,'run',timeout=120);assert (w/'run.log').read_text().strip()=='cases=1048576';v.write_json(w/'result.json',{'all_passed':True,'source_cases':1048576,'original_parser_and_swap_bodies':True,'helper_replacements':False,'scope':'Every16-bit extended length, every first-byte/second-byte pair, eight supplied length boundaries; full input/output byte frames and wire oracle. Not all length/type cross-products, counts source cases not retained runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
