"""Original publishing APIs: ordered invalid-argument rejection, full initialized frames."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';src=w/'entry.c'
src.write_text(r'''#include "mqtt_sn/mqtt_sn_client.c"
#include <assert.h>
#include <stdio.h>
#include <limits.h>
int main(void){unsigned count=0;for(unsigned i=0;i<256;i++){
 MqttSnClientContext c,saved;memset(&c,0xCC,sizeof c);memcpy(&saved,&c,sizeof c);char topic,payload;uint16_t out=0x5AA5;
 MqttSnQosLevel q=(MqttSnQosLevel)(i*0x01010101u);bool_t retain=i%2?INT_MIN:INT_MAX;
 assert(mqttSnClientPublish(NULL,NULL,NULL,SIZE_MAX,q,retain,-1,NULL)==ERROR_INVALID_PARAMETER);count++;
 assert(mqttSnClientPublish(NULL,&topic,&payload,SIZE_MAX,q,retain,-1,&out)==ERROR_INVALID_PARAMETER);count++;
 assert(mqttSnClientPublish(&c,NULL,&payload,SIZE_MAX,q,retain,-1,&out)==ERROR_INVALID_PARAMETER);count++;
 assert(mqttSnClientPublish(&c,&topic,NULL,1,q,retain,-1,&out)==ERROR_INVALID_PARAMETER);count++;
 assert(mqttSnClientPublish(&c,&topic,&payload+1,SIZE_MAX,q,retain,-1,NULL)==ERROR_INVALID_PARAMETER);count++;
 assert(mqttSnClientUpdateWillMessage(NULL,NULL,NULL,SIZE_MAX,q,retain)==ERROR_INVALID_PARAMETER);count++;
 assert(mqttSnClientUpdateWillMessage(NULL,&topic,&payload,SIZE_MAX,q,retain)==ERROR_INVALID_PARAMETER);count++;
 assert(mqttSnClientUpdateWillMessage(&c,NULL,&payload,SIZE_MAX,q,retain)==ERROR_INVALID_PARAMETER);count++;
 assert(mqttSnClientUpdateWillMessage(&c,&topic,NULL,1,q,retain)==ERROR_INVALID_PARAMETER);count++;
 assert(out==0x5AA5 && memcmp(&c,&saved,sizeof c)==0);
 }assert(count==2304);printf("cases=%u\n",count);return 0;}
''')
extra={native,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h',src};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(src);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'native')];v.command_run(a,w,'compile');v.command_run([str(w/'native')],w,'run');assert (w/'run.log').read_text().strip()=='cases=2304';v.write_json(w/'result.json',{'all_passed':True,'source_cases':2304,'Publish':1280,'UpdateWillMessage':1024,'scope':'Ordered argument-error rejection; original source, ASan/UBSan, O3/LTO, counts source cases not guaranteed runtime calls.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
