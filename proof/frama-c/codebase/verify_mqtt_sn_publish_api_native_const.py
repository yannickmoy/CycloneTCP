"""Original MQTT-SN inactive publishing APIs, argument rejection and output aliases."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';jobs=[]
for f in ['Publish','UpdateWillMessage']:
 for state in [0,1,2,6,7,8,9,10,2147483647,2147483648,4294967295]:
  d=w/(f+'-'+str(state));d.mkdir();src=d/'entry.c';publish=f=='Publish';body='unsigned long count=0;\n'
  body+='for(unsigned k=0;k<256;k++)for(unsigned j=0;j<3;j++)for(unsigned p=0;p<2;p++){static const MqttSnClientContext c={.state=(MqttSnClientState)'+str(state)+'U};char topic,payload;uint16_t out=(uint16_t)(k*257);bool_t dup=(int[]){0,INT_MIN,INT_MAX}[j];systemTicks=(uint32_t)(k*0x01010101u);uint32_t ticks=systemTicks;MqttSnClientContext saved;memcpy(&saved,&c,sizeof c);\n'
  call='mqttSnClient'+f+'((MqttSnClientContext*)&c,&topic,p?&payload+1:NULL,p?SIZE_MAX:0,(MqttSnQosLevel)(k*0x01010101u),(bool_t)(k%2?INT_MIN:INT_MAX)'
  if publish:
   body+='assert('+call+',dup,&out)==ERROR_NOT_CONNECTED);assert(out==(dup?k*257:0));assert(memcmp(&c,&saved,sizeof c)==0);count++;\n'
   body+='if(!dup){assert('+call+',0,NULL)==ERROR_NOT_CONNECTED);assert(memcmp(&c,&saved,sizeof c)==0);count++;}\n'
  else:body+='assert('+call+ ')==ERROR_NOT_CONNECTED);assert(memcmp(&c,&saved,sizeof c)==0);count++;\n'
  body+='assert(systemTicks==ticks);}\n'
  n=2048 if publish else 1536
  body+='assert(count=='+str(n)+');printf("cases=%lu\\n",count);'
  src.write_text('#include "mqtt_sn/mqtt_sn_client.c"\n#include "'+str(r.parent/'Common/os_port_none.c')+'"\n#include <assert.h>\n#include <stdio.h>\n#include <limits.h>\nint main(void){'+body+'return 0;}\n');a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(src);a+=['-O3','-flto','-finline-limit=10000','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'native')];jobs.append((f,state,n,d,a))
extra={native,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'}|set(w.rglob('*.c'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);results=[]
try:
 for f,state,n,d,a in jobs:
  row={'function':'mqttSnClient'+f,'state':state,'source_cases':n}
  try:
   v.command_run(a,d,'compile');v.command_run([str(d/'native')],d,'run');assert (d/'run.log').read_text().strip()=='cases='+str(n);row['passed']=True
  except RuntimeError as e:row.update(passed=False,error=str(e))
  results.append(row);print(f,state,row['passed'],flush=True)
 v.write_json(w/'result.json',{'fixtures':results,'all_passed':all(x['passed'] for x in results),'source_fixture_count':len(results),'total_source_cases':sum(x['source_cases'] for x in results if x['passed']),'original_target_bodies':True,'helper_replacements':False,'scope':'O3/LTO specialized state fixtures; source cases, not guaranteed runtime calls. Paired 256 values, three signed dup values, two payload shapes; external and null outputs for Publish; native context-member aliases excluded after failed linker attempts.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
