"""Original response handlers and parsers, all short payload sizes and buffer offsets."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';src=w/'entry.c';sizes={'Register':4,'Publish':5}
src.write_text(r'''#include "mqtt_sn/mqtt_sn_client.h"
#include "mqtt_sn/mqtt_sn_client_message.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
error_t __wrap_mqttSnClientSendDatagram(MqttSnClientContext*c,const void*p,size_t n){(void)c;(void)p;(void)n;fputs("EXCLUDED_SEND\n",stderr);abort();}
static error_t call(MqttSnClientContext *c,const MqttSnMessage*m,const IpAddr *addr,uint16_t port){
#if PROOF_SHORT_GW
 return PROOF_SHORT_TARGET(c,m,addr,port);
#else
 return PROOF_SHORT_TARGET(c,m);
#endif
}
int main(void){
 _Static_assert(MQTT_SN_CLIENT_SUPPORT==ENABLED&&MQTT_SN_CLIENT_DTLS_SUPPORT==ENABLED&&MQTT_SN_MAX_MSG_SIZE==1024,"profile");_Static_assert(sizeof(PROOF_SHORT_WIRE)==PROOF_SHORT_MINIMUM&&PROOF_SHORT_LENGTH<PROOF_SHORT_MINIMUM,"wire size");
#if PROOF_SHORT_SENTINEL
 MqttSnClientContext active={0};MqttSnMessage valid={.pos=0,.length=PROOF_SHORT_MINIMUM,.buffer={0,1}};
#if PROOF_SHORT_PUBLISH
 valid.buffer[0]=0x20;
#endif
 return call(&active,&valid,NULL,0);
#endif
 static const MqttSnClientContext ro={0};unsigned count=0;
 for(unsigned pos=0;pos<=1024;pos++)for(unsigned shape=0;shape<4;shape++){
  struct {unsigned char before[16];MqttSnMessage m;unsigned char after[16];} a,expectedA;MqttSnClientContext c,expectedC;IpAddr addr,expectedAddr;
  memset(&a,(unsigned char)pos,sizeof a);memset(&c,(unsigned char)~pos,sizeof c);memset(&addr,(unsigned char)(pos^0x55),sizeof addr);
  MqttSnMessage *m=shape==3?&c.message:&a.m;m->pos=pos;m->length=pos+PROOF_SHORT_LENGTH;
  memcpy(&expectedA,&a,sizeof a);memcpy(&expectedC,&c,sizeof c);memcpy(&expectedAddr,&addr,sizeof addr);
  MqttSnClientContext *ctx=shape==0?NULL:shape==1?(MqttSnClientContext*)&ro:shape==2?(MqttSnClientContext*)(&ro+1):&c;
  assert(call(ctx,m,shape%2?&addr:NULL,(uint16_t)(pos*257))==ERROR_INVALID_LENGTH);
  assert(memcmp(&a,&expectedA,sizeof a)==0&&memcmp(&c,&expectedC,sizeof c)==0&&memcmp(&addr,&expectedAddr,sizeof addr)==0);count++;
 }
 static const MqttSnMessage readonly={.pos=0,.length=PROOF_SHORT_LENGTH};assert(call((MqttSnClientContext*)&ro,&readonly,NULL,65535)==ERROR_INVALID_LENGTH);count++;
 printf("cases=%u\n",count);assert(count==4101);return 0;}
''')
extra={pathlib.Path(__file__),native,src,run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 results=[];sentinels={}
 for name,size in sizes.items():
  for n in range(size):
   nd=w/(name+'-'+str(n));nd.mkdir();cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=['mqtt_sn/mqtt_sn_client_message.c','mqtt_sn/mqtt_sn_message.c',str(r.parent/'Common/cpu_endian.c'),'-DPROOF_SHORT_TARGET=mqttSnClientProcess'+name,'-DPROOF_SHORT_WIRE=MqttSn'+name,f'-DPROOF_SHORT_GW={int(name=="GwInfo")}',f'-DPROOF_SHORT_PUBLISH={int(name=="Publish")}',f'-DPROOF_SHORT_MINIMUM={size}',f'-DPROOF_SHORT_LENGTH={n}','-O3','-flto','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(nd/'native')];
   if name in ['Register','Publish']:cmd+=['mqtt_sn/mqtt_sn_client_misc.c','mqtt_sn/mqtt_sn_debug.c','-O1','-fno-inline','-fno-lto','-Wl,--wrap=mqttSnClientSendDatagram']
   rec={'function':'mqttSnClientProcess'+name,'payload_length':n,'minimum':size}
   try:v.command_run(cmd,nd,'compile',timeout=120);v.command_run([str(nd/'native')],nd,'run',timeout=120);log=(nd/'run.log').read_text();rec['source_cases']=int(re.search(r'cases=(\d+)',log)[1]);rec['passed']=rec['source_cases']==4101
   except (RuntimeError,subprocess.TimeoutExpired) as e:rec.update(passed=False,error=str(e))
   results.append(rec);print(rec,flush=True)
   if n==0:
    control=w/(name+'-sentinel-control');control.mkdir();test=cmd.copy();test[test.index('-o')+1]=str(control/'native');test+=['-DPROOF_SHORT_SENTINEL=1'];v.command_run(test,control,'compile',timeout=120);v.write_json(control/'command.json',[str(control/'native')]);cp=subprocess.run([str(control/'native')],capture_output=True,text=True,timeout=30);(control/'run.log').write_text(cp.stdout+cp.stderr);sentinel={'exit_code':cp.returncode,'marker_seen':'EXCLUDED_SEND' in cp.stderr,'expectation_met':cp.returncode==-6 and 'EXCLUDED_SEND' in cp.stderr};v.write_json(control/'result.json',sentinel);assert sentinel['expectation_met'];sentinels[name]=sentinel

 v.write_json(w/'result.json',{'all_passed':all(x['passed'] for x in results),'source_cases':sum(x.get('source_cases',0) for x in results),'fixtures':results,'sentinel_controls':sentinels,'instrumentation':'Both handlers use original target/parser/endian and misc/formatter/debug bodies, O1/no-inline/no-LTO, and one typed linker abort wrapper for the excluded transport send. No network transmission; one valid-message control per handler reaches the sentinel.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
