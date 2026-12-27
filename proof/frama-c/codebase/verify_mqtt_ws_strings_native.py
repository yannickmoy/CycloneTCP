"""Exercise original hostname/URI setters under both WebSocket feature profiles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--ws',choices=['enabled','disabled'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(MQTT_CLIENT_MAX_HOST_LEN==32 && MQTT_CLIENT_MAX_URI_LEN==16,"Reviewed string bounds");
typedef struct {error_t (*set)(MqttClientContext*,const char*);unsigned limit;size_t offset;} Case;
#if MQTT_CLIENT_WS_SUPPORT == ENABLED
static const Case cases[]={{mqttClientSetHost,32,offsetof(MqttClientContext,settings.host)},{mqttClientSetUri,16,offsetof(MqttClientContext,settings.uri)}};
#else
static const Case cases[]={{mqttClientSetHost,32,0},{mqttClientSetUri,16,0}};
#endif
static unsigned long regular,short_cases,length_cases,aliases,null_cases,readonly_cases,partial;
static void check(const Case *c,const char *source){
 size_t n=0;while(source[n])n++;assert(n<70000);
 char *saved=malloc(n+1);assert(saved);memcpy(saved,source,n+1);
 struct {uint64_t before;MqttClientContext context;uint64_t after;} frame,expected;
 memset(&frame,0xa5,sizeof frame);memcpy(&expected,&frame,sizeof frame);
#if MQTT_CLIENT_WS_SUPPORT == ENABLED
 if(n<=c->limit)for(size_t i=0;i<=n;i++)((char*)&expected.context)[c->offset+i]=source[i];
#endif
 error_t error=c->set(&frame.context,source);
 assert(error==(n<=c->limit?NO_ERROR:ERROR_INVALID_LENGTH));assert(!memcmp(&frame,&expected,sizeof frame));assert(!memcmp(saved,source,n+1));free(saved);
}
int main(void){
 char text[70000];
 for(unsigned which=0;which<2;which++){
 const Case *c=&cases[which];
 for(unsigned n=0;n<=64;n++)for(unsigned value=0;value<256;value++){
  for(unsigned i=0;i<n;i++)text[i]=(char)value;text[n]=0;check(c,text);regular++;
 }
 for(unsigned value=0;value<65536;value++){text[0]=(char)(value/256);text[1]=(char)(value%256);text[2]=0;check(c,text);short_cases++;}
 for(unsigned n=0;n<=4096;n++){for(unsigned i=0;i<n;i++)text[i]=(char)(1+(i*37+n)%255);text[n]=0;check(c,text);length_cases++;}
 memset(text,'Q',65536);text[65536]=0;check(c,text);length_cases++;
#if MQTT_CLIENT_WS_SUPPORT == ENABLED
 for(unsigned n=0;2*(n+1)<=c->limit+1;n++)for(unsigned value=1;value<256;value++){
  MqttClientContext context,expected;memset(&context,0xa5,sizeof context);
  char *source=(char*)&context+c->offset+n+1;for(unsigned i=0;i<n;i++)source[i]=(char)value;source[n]=0;
  memcpy(&expected,&context,sizeof context);for(unsigned i=0;i<=n;i++)((char*)&expected)[c->offset+i]=source[i];
  assert(c->set(&context,source)==NO_ERROR);assert(!memcmp(&context,&expected,sizeof context));aliases++;
 }
#endif
 for(unsigned value=0;value<256;value++){
  char *byte=malloc(1);assert(byte);*byte=(char)value;assert(c->set(NULL,byte)==ERROR_INVALID_PARAMETER);free(byte);null_cases++;
 }
 MqttClientContext context,saved;memset(&context,0xa5,sizeof context);memcpy(&saved,&context,sizeof context);
 assert(c->set(&context,NULL)==ERROR_INVALID_PARAMETER);assert(!memcmp(&context,&saved,sizeof context));null_cases++;
 assert(c->set(NULL,NULL)==ERROR_INVALID_PARAMETER);null_cases++;
 static const MqttClientContext readonly_context={0};
 assert(c->set((MqttClientContext*)&readonly_context,NULL)==ERROR_INVALID_PARAMETER);readonly_cases++;
 unsigned begin=MQTT_CLIENT_WS_SUPPORT==ENABLED?c->limit+1:0;
 for(unsigned n=begin;n<1024;n++){
  memset(text,'R',n);text[n]=0;assert(c->set((MqttClientContext*)&readonly_context,text)==(n<=c->limit?NO_ERROR:ERROR_INVALID_LENGTH));readonly_cases++;
 }
 for(unsigned n=0;n<=c->limit;n++){
  MqttClientContext unwritten;for(unsigned i=0;i<n;i++)text[i]='a'+i%26;text[n]=0;
  assert(c->set(&unwritten,text)==NO_ERROR);
#if MQTT_CLIENT_WS_SUPPORT == ENABLED
  for(unsigned i=0;i<=n;i++)assert(((char*)&unwritten)[c->offset+i]==text[i]);
#endif
  partial++;
 }
 }
 printf("regular=%lu; short=%lu; lengths=%lu; aliases=%lu; null=%lu; readonly=%lu; partial=%lu; ws=%u; original bodies and complete initialized frames passed\n",regular,short_cases,length_cases,aliases,null_cases,readonly_cases,partial,MQTT_CLIENT_WS_SUPPORT);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a[1:1]=['-DMQTT_CLIENT_WS_SUPPORT='+args.ws.upper()];a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|short|lengths|aliases|null|readonly|partial|ws)=(\d+);',(w/'run.log').read_text())};assert len(counts)==8;assert counts['ws']==(1 if args.ws=='enabled' else 0);counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
