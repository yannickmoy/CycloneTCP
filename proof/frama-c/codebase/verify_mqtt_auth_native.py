"""Check original authentication setter within the source-stability contract."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(MQTT_CLIENT_MAX_USERNAME_LEN==16 && MQTT_CLIENT_MAX_PASSWORD_LEN==16,"Reviewed string bounds");
static unsigned long regular,grid,ordered,shared,tail,early,null_cases,readonly_cases,partial;
static void fill(char *s,unsigned n,unsigned seed){for(unsigned k=0;k<n;k++)s[k]=(char)(1+(k*37+seed)%255);s[n]=0;}
static void check(const char *user,const char *pass){
 size_t n=0,m=0;while(user[n])n++;while(pass[m])m++;assert(n<128 && m<128);char olduser[128],oldpass[128];memcpy(olduser,user,n+1);memcpy(oldpass,pass,m+1);
 struct {uint64_t before;MqttClientContext context;uint64_t after;} frame,expected;
 memset(&frame,0xa5,sizeof frame);memcpy(&expected,&frame,sizeof frame);int good=n<=16 && m<=16;
 if(good){for(size_t k=0;k<=n;k++)expected.context.settings.username[k]=user[k];for(size_t k=0;k<=m;k++)expected.context.settings.password[k]=pass[k];}
 assert(mqttClientSetAuthInfo(&frame.context,user,pass)==(good?NO_ERROR:ERROR_INVALID_LENGTH));assert(!memcmp(&frame,&expected,sizeof frame));assert(!memcmp(olduser,user,n+1) && !memcmp(oldpass,pass,m+1));
}
int main(void){
 char user[128],pass[128];
 for(unsigned seed=0;seed<65536;seed++){fill(user,seed%18,seed/18);fill(pass,seed/18%18,seed);check(user,pass);regular++;}
 for(unsigned n=0;n<=64;n++)for(unsigned m=0;m<=64;m++){fill(user,n,n+m);fill(pass,m,n*17+m);check(user,pass);grid++;}
 for(unsigned n=0;n<=16;n++)for(unsigned m=0;m<=16;m++)for(unsigned seed=1;seed<256;seed++){
  MqttClientContext context,expected;memset(&context,0xa5,sizeof context);fill(context.settings.password,n,seed);fill(pass,m,seed+7);memcpy(&expected,&context,sizeof context);
  for(unsigned k=0;k<=n;k++)expected.settings.username[k]=context.settings.password[k];for(unsigned k=0;k<=m;k++)expected.settings.password[k]=pass[k];
  assert(mqttClientSetAuthInfo(&context,context.settings.password,pass)==NO_ERROR);assert(!memcmp(&context,&expected,sizeof context));ordered++;
 }
 for(unsigned n=0;n<=16;n++)for(unsigned seed=1;seed<256;seed++){fill(user,n,seed);check(user,user);shared++;}
 for(unsigned n=0;n<=6;n++)for(unsigned m=0;m<=8;m++)for(unsigned seed=1;seed<256;seed++){
  MqttClientContext context,expected;memset(&context,0xa5,sizeof context);fill(user,n,seed);fill(context.settings.username+8,m,seed+11);memcpy(&expected,&context,sizeof context);
  for(unsigned k=0;k<=n;k++)expected.settings.username[k]=user[k];for(unsigned k=0;k<=m;k++)expected.settings.password[k]=context.settings.username[8+k];
  assert(mqttClientSetAuthInfo(&context,user,context.settings.username+8)==NO_ERROR);assert(!memcmp(&context,&expected,sizeof context));tail++;
 }
 static const MqttClientContext readonly_context={0};
 for(unsigned n=17;n<=32;n++)for(unsigned value=0;value<256;value++){
  fill(user,n,value);char *byte=malloc(1);assert(byte);*byte=(char)value;assert(mqttClientSetAuthInfo((MqttClientContext*)&readonly_context,user,byte)==ERROR_INVALID_LENGTH);free(byte);early++;
 }
 for(unsigned mask=0;mask<7;mask++)for(unsigned value=0;value<256;value++){
  char *u=malloc(1),*p=malloc(1);assert(u&&p);*u=(char)value;*p=(char)(255-value);
  assert(mqttClientSetAuthInfo(mask&1?(MqttClientContext*)&readonly_context:NULL,mask&2?u:NULL,mask&4?p:NULL)==ERROR_INVALID_PARAMETER);free(u);free(p);null_cases++;
 }
 for(unsigned value=0;value<256;value++){
  fill(user,17,value);fill(pass,1,value);assert(mqttClientSetAuthInfo((MqttClientContext*)&readonly_context,user,pass)==ERROR_INVALID_LENGTH);readonly_cases++;
  fill(user,16,value);fill(pass,17,value);assert(mqttClientSetAuthInfo((MqttClientContext*)&readonly_context,user,pass)==ERROR_INVALID_LENGTH);readonly_cases++;
 }
 for(unsigned n=0;n<=16;n++)for(unsigned m=0;m<=16;m++){
  MqttClientContext context;fill(user,n,n+m);fill(pass,m,n*17+m);assert(mqttClientSetAuthInfo(&context,user,pass)==NO_ERROR);
  for(unsigned k=0;k<=n;k++)assert(context.settings.username[k]==user[k]);for(unsigned k=0;k<=m;k++)assert(context.settings.password[k]==pass[k]);partial++;
 }
 printf("regular=%lu; grid=%lu; ordered=%lu; shared=%lu; tail=%lu; early=%lu; null=%lu; readonly=%lu; partial=%lu; original body, conditional input reads, ordered safe aliases and complete initialized frames passed\n",regular,grid,ordered,shared,tail,early,null_cases,readonly_cases,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|grid|ordered|shared|tail|early|null|readonly|partial)=(\d+);',(w/'run.log').read_text())};assert len(counts)==9;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
