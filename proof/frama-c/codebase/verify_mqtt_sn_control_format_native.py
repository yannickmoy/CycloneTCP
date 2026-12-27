"""Original DISCONNECT and PINGRESP bodies with byte-level wire and full-frame oracles."""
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
static void check(unsigned duration,unsigned pattern,int disconnect){
 Box box,expected;memset(&box,pattern,sizeof box);box.m.pos=SIZE_MAX-123;box.m.length=SIZE_MAX;
 for(size_t i=0;i<sizeof(box.m.buffer);i++)box.m.buffer[i]=(i*29+pattern)&255;
 memcpy(&expected,&box,sizeof box);
 error_t e=disconnect?mqttSnFormatDisconnect(&box.m,(uint16_t)duration):mqttSnFormatPingResp(&box.m);
 size_t n=disconnect&&duration?4:2;expected.m.buffer[0]=n;expected.m.buffer[1]=disconnect?MQTT_SN_MSG_TYPE_DISCONNECT:MQTT_SN_MSG_TYPE_PINGRESP;
 if(n==4){expected.m.buffer[2]=duration/256;expected.m.buffer[3]=duration%256;}
 expected.m.buffer[n]=0;expected.m.length=n;assert(e==NO_ERROR);assert(memcmp(&box,&expected,sizeof box)==0);
}
int main(void){for(unsigned d=0;d<65536;d++)for(unsigned p=0;p<8;p++)check(d,p*37,1);for(unsigned p=0;p<256;p++)check(0,p,0);puts("disconnect=524288 pingresp=256 total=524544");return 0;}
''')
extra={pathlib.Path(__file__),native,run/'run-inputs.json',profile/'config/net_config.h',src};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 exe=w/'native.bin';cc=shlex.split(native.read_text());cc.remove('-fsyntax-only');cc[-1]=str(src);cc+=['mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-O2','-g','-fno-omit-frame-pointer','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-Werror=implicit-function-declaration','-Werror=incompatible-pointer-types','-o',str(exe)];v.command_run(cc,w,'compile',timeout=120);v.command_run(['nm','-u',str(exe)],w,'undefined');assert not re.search(r'\b(?:mqttSn\w+|swapInt16)\b',(w/'undefined.log').read_text());v.command_run([str(exe)],w,'run',timeout=180);assert (w/'run.log').read_text().strip()=='disconnect=524288 pingresp=256 total=524544';v.write_json(w/'result.json',{'all_passed':True,'disconnect_source_cases':524288,'pingresp_source_cases':256,'total_source_cases':524544,'actual_header_swap_bodies':True,'helper_replacements':False,'scope':'Every uint16 duration, eight complete message/canary patterns; 256 PINGRESP patterns. Original bodies, independent wire oracle, complete context/canary frame. Counts source cases; O2 may optimize runtime calls.'});print('524544 scoped native source cases pass',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
