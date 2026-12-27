"""Check original MQTT-SN identifier setter, conditional writes and byte-exact frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt_sn/mqtt_sn_client.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(MQTT_SN_CLIENT_MAX_ID_LEN==23,"Reviewed identifier bound");
static unsigned long regular,short_cases,length_cases,aliases,null_cases,readonly_cases,partial;
static void check(const char *source){
 size_t n=0;while(source[n])n++;assert(n<70000);
 char *saved=malloc(n+1);assert(saved);memcpy(saved,source,n+1);
 struct {uint64_t before;MqttSnClientContext context;uint64_t after;} frame,expected;
 memset(&frame,0xa5,sizeof frame);memcpy(&expected,&frame,sizeof frame);
 if(n<=MQTT_SN_CLIENT_MAX_ID_LEN)for(size_t i=0;i<=n;i++)expected.context.clientId[i]=source[i];
 error_t error=mqttSnClientSetIdentifier(&frame.context,source);
 assert(error==(n<=MQTT_SN_CLIENT_MAX_ID_LEN?NO_ERROR:ERROR_INVALID_LENGTH));assert(!memcmp(&frame,&expected,sizeof frame));assert(!memcmp(saved,source,n+1));free(saved);
}
int main(void){
 char text[70000];
 for(unsigned n=0;n<=64;n++)for(unsigned value=0;value<256;value++){
  for(unsigned i=0;i<n;i++)text[i]=(char)value;text[n]=0;check(text);regular++;
 }
 for(unsigned value=0;value<65536;value++){text[0]=(char)(value/256);text[1]=(char)(value%256);text[2]=0;check(text);short_cases++;}
 for(unsigned n=0;n<=4096;n++){for(unsigned i=0;i<n;i++)text[i]=(char)(1+(i*37+n)%255);text[n]=0;check(text);length_cases++;}
 memset(text,'Q',65536);text[65536]=0;check(text);length_cases++;
 for(unsigned n=0;n<=11;n++)for(unsigned value=1;value<256;value++){
  MqttSnClientContext context,expected;memset(&context,0xa5,sizeof context);
  char *source=context.clientId+n+1;for(unsigned i=0;i<n;i++)source[i]=(char)value;source[n]=0;
  memcpy(&expected,&context,sizeof context);for(unsigned i=0;i<=n;i++)expected.clientId[i]=source[i];
  assert(mqttSnClientSetIdentifier(&context,source)==NO_ERROR);assert(!memcmp(&context,&expected,sizeof context));aliases++;
 }
 for(unsigned value=0;value<256;value++){
  char *byte=malloc(1);assert(byte);*byte=(char)value;assert(mqttSnClientSetIdentifier(NULL,byte)==ERROR_INVALID_PARAMETER);free(byte);null_cases++;
 }
 MqttSnClientContext context,saved;memset(&context,0xa5,sizeof context);memcpy(&saved,&context,sizeof context);
 assert(mqttSnClientSetIdentifier(&context,NULL)==ERROR_INVALID_PARAMETER);assert(!memcmp(&context,&saved,sizeof context));null_cases++;
 assert(mqttSnClientSetIdentifier(NULL,NULL)==ERROR_INVALID_PARAMETER);null_cases++;
 static const MqttSnClientContext readonly_context={0};
 assert(mqttSnClientSetIdentifier((MqttSnClientContext*)&readonly_context,NULL)==ERROR_INVALID_PARAMETER);readonly_cases++;
 for(unsigned n=24;n<1024;n++){
  memset(text,'R',n);text[n]=0;assert(mqttSnClientSetIdentifier((MqttSnClientContext*)&readonly_context,text)==ERROR_INVALID_LENGTH);readonly_cases++;
 }
 for(unsigned n=0;n<=23;n++){
  MqttSnClientContext unwritten;for(unsigned i=0;i<n;i++)text[i]='a'+i%26;text[n]=0;
  assert(mqttSnClientSetIdentifier(&unwritten,text)==NO_ERROR);for(unsigned i=0;i<=n;i++)assert(unwritten.clientId[i]==text[i]);partial++;
 }
 printf("regular=%lu; short=%lu; lengths=%lu; aliases=%lu; null=%lu; readonly=%lu; partial=%lu; original body, conditional writes and complete initialized frames passed\n",regular,short_cases,length_cases,aliases,null_cases,readonly_cases,partial);
}
''');
import inventory
installed=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c');source=installed.read_text();f=next(x for x in inventory.definitions(source) if x['name']=='strcpy');body=source[f['start']:f['end']];renamed=body.replace('strcpy(', 'checked_model_strcpy(',1);assert v.verify.tokens(renamed.replace('checked_model_strcpy(', 'strcpy(',1))==v.verify.tokens(body)
s=control.read_text();s=s.replace('static void check(', 'static unsigned long model_calls;\n'+renamed+'\nstatic void check(',1)
mark='char *saved=malloc(n+1);assert(saved);memcpy(saved,source,n+1);'
s=s.replace(mark,mark+r'''
 char *copy=malloc(n+3);assert(copy);memset(copy,0xa5,n+3);
 assert(checked_model_strcpy(copy+1,source)==copy+1);
 for(size_t k=0;k<=n;k++)assert(copy[k+1]==source[k]);
 assert((unsigned char)copy[0]==0xa5 && (unsigned char)copy[n+2]==0xa5);free(copy);model_calls++;
''')
s=s.replace('printf("regular=', 'printf("model_calls=%lu; ",model_calls);\n printf("regular=');control.write_text(s)

extra={installed,src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt_sn/mqtt_sn_client.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(regular|short|lengths|aliases|null|readonly|partial)=(\d+);',(w/'run.log').read_text())};assert len(counts)==7;counts.update(model_calls=int(re.search(r'model_calls=(\d+);',(w/'run.log').read_text()).group(1)),actual_source_bodies=True,omitted_definitions=[],model_body_source=str(installed),model_body_sha256=v.digest(installed),model_body_only_renamed=True);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
