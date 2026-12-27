"""Original dispatcher/header-parser rejection for empty and truncated headers."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';src=w/'entry.c'
src.write_text(r'''#include "mqtt_sn/mqtt_sn_client.h"
#include "mqtt_sn/mqtt_sn_client_message.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
error_t __wrap_mqttSnClientSendDatagram(MqttSnClientContext*c,const void*p,size_t n){(void)c;(void)p;(void)n;fputs("EXCLUDED_SEND\n",stderr);abort();}
int main(void){
 _Static_assert(MQTT_SN_CLIENT_SUPPORT==ENABLED&&MQTT_SN_CLIENT_DTLS_SUPPORT==ENABLED&&MQTT_SN_MAX_MSG_SIZE==1024,"profile");
#if PROOF_SENTINEL
 MqttSnClientContext active={0};MqttSnMessage valid={.length=2,.buffer={2,MQTT_SN_MSG_TYPE_PINGREQ}};return mqttSnClientProcessMessage(&active,&valid,NULL,0);
#endif
 static const MqttSnClientContext ro={0};unsigned count=0;const size_t positions[]={0,1,1024,SIZE_MAX,UINT32_MAX};
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned k=0;k<5;k++)for(unsigned shape=0;shape<4;shape++){
  struct {unsigned char before[16];MqttSnMessage m;unsigned char after[16];} a,expectedA;MqttSnClientContext c,expectedC;IpAddr addr,expectedAddr;
  memset(&a,(unsigned char)pattern,sizeof a);memset(&c,(unsigned char)~pattern,sizeof c);memset(&addr,(unsigned char)(pattern^0x55),sizeof addr);
  MqttSnMessage *m=shape==3?&c.message:&a.m;m->pos=positions[k];m->length=PROOF_HEADER_LENGTH;m->buffer[0]=PROOF_HEADER_LENGTH==1?(uint8_t)pattern:1;
  memcpy(&expectedA,&a,sizeof a);memcpy(&expectedC,&c,sizeof c);memcpy(&expectedAddr,&addr,sizeof addr);
  MqttSnClientContext *ctx=shape==0?NULL:shape==1?(MqttSnClientContext*)&ro:shape==2?(MqttSnClientContext*)(&ro+1):&c;
  assert(mqttSnClientProcessMessage(ctx,m,shape%2?&addr:NULL,(uint16_t)(pattern*257))==ERROR_INVALID_LENGTH);
  assert(memcmp(&a,&expectedA,sizeof a)==0&&memcmp(&c,&expectedC,sizeof c)==0&&memcmp(&addr,&expectedAddr,sizeof addr)==0);count++;
 }
 static const MqttSnMessage readonly={.pos=SIZE_MAX,.length=PROOF_HEADER_LENGTH,.buffer={1}};assert(mqttSnClientProcessMessage((MqttSnClientContext*)&ro,(MqttSnMessage*)&readonly,NULL,65535)==ERROR_INVALID_LENGTH);count++;
 printf("cases=%u\n",count);assert(count==5121);return 0;}
''')
extra={pathlib.Path(__file__),native,src,run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 results=[];sentinel={}
 for n in range(4):
  nd=w/str(n);nd.mkdir();cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=['mqtt_sn/mqtt_sn_client_message.c','mqtt_sn/mqtt_sn_message.c','mqtt_sn/mqtt_sn_client_misc.c','mqtt_sn/mqtt_sn_debug.c',str(r.parent/'Common/cpu_endian.c'),str(r.parent/'Common/os_port_none.c'),f'-DPROOF_HEADER_LENGTH={n}','-O1','-fno-inline','-fno-lto','-Wl,--wrap=mqttSnClientSendDatagram','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(nd/'native')];rec={'header_length':n}
  try:v.command_run(cmd,nd,'compile',timeout=120);v.command_run([str(nd/'native')],nd,'run',timeout=120);log=(nd/'run.log').read_text();rec['source_cases']=int(re.search(r'cases=(\d+)',log)[1]);rec['passed']=rec['source_cases']==5121
  except (RuntimeError,subprocess.TimeoutExpired) as e:rec.update(passed=False,error=str(e))
  results.append(rec);print(rec,flush=True)
  if n==0:
   control=w/'sentinel-control';control.mkdir();test=cmd.copy();test[test.index('-o')+1]=str(control/'native');test+=['-DPROOF_SENTINEL=1'];v.command_run(test,control,'compile',timeout=120);v.write_json(control/'command.json',[str(control/'native')]);cp=subprocess.run([str(control/'native')],capture_output=True,text=True,timeout=30);(control/'run.log').write_text(cp.stdout+cp.stderr);sentinel={'exit_code':cp.returncode,'marker_seen':'EXCLUDED_SEND' in cp.stderr,'expectation_met':cp.returncode==-6 and 'EXCLUDED_SEND' in cp.stderr};v.write_json(control/'result.json',sentinel);assert sentinel['expectation_met']
 v.write_json(w/'result.json',{'all_passed':all(x['passed'] for x in results),'source_cases':sum(x.get('source_cases',0) for x in results),'fixtures':results,'sentinel_control':sentinel,'instrumentation':'Original dispatcher/parser/misc/debug/endian/clock bodies; O1/no-inline/no-LTO, ASan/UBSan. One typed transport-send abort wrapper. Valid PINGREQ control reaches sentinel; no short-header case may do so. No network transmission.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
