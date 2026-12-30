"""Diagnose source mutation between the original setter's two length checks/copies."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=run/'mqtt__mqtt_client.c/native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mqtt/mqtt_client.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(MQTT_CLIENT_MAX_USERNAME_LEN==16 && MQTT_CLIENT_MAX_PASSWORD_LEN==16,"Reviewed string bounds");
_Static_assert(offsetof(MqttClientContext,settings.password)==offsetof(MqttClientContext,settings.username)+17,"Adjacent output arrays");
int main(void){
 unsigned named_overwrites=0,first_named_delta=0,first_named_n=0;
 unsigned cases=0,oversized_copies=0;size_t first_offset=0;unsigned first_delta=0,first_n=0,first_changed=0;
 const size_t topic=offsetof(MqttClientContext,settings.willMessage.topic);
 const size_t u=offsetof(MqttClientContext,settings.username),p=offsetof(MqttClientContext,settings.password);
 for(unsigned delta=1;delta<=16;delta++)for(unsigned n=0;n<=16;n++){
  struct {uint64_t before;MqttClientContext context;uint64_t after;} frame,expected;
  memset(&frame,0xa5,sizeof frame);char *bytes=(char*)&frame.context;
  for(unsigned k=0;k<delta;k++)bytes[u-delta+k]='P';bytes[u]=0;
  char user[17];for(unsigned k=0;k<n;k++)user[k]='U';user[n]=0;
  const char *password=bytes+u-delta;
  assert(strlen(user)==n && strlen(password)==delta);assert(n<=16 && delta<=16);
  /* The first copy has a separate external source. After it, the password
     source ends at username[n], still strictly before the password array. */
  assert(u+n<p);
  memcpy(&expected,&frame,sizeof frame);char *wanted=(char*)&expected.context;
  for(unsigned k=0;k<n;k++)wanted[u+k]='U';wanted[u+n]=0;
  for(unsigned k=0;k<delta;k++)wanted[p+k]='P';
  for(unsigned k=0;k<n;k++)wanted[p+delta+k]='U';wanted[p+delta+n]=0;
  assert(mqttClientSetAuthInfo(&frame.context,user,password)==NO_ERROR);
  assert(!memcmp(&frame,&expected,sizeof frame));assert(strlen(frame.context.settings.username)==n);
  assert(strlen((char*)&frame.context+p)==delta+n);cases++;
  if((unsigned char)bytes[topic]!=0xa5){named_overwrites++;if(!first_named_delta){first_named_delta=delta;first_named_n=n;}assert((unsigned char)frame.context.settings.willMessage.topic[0]!=0xa5);}
  if(delta+n>16){
   assert((unsigned char)bytes[p+17]!=0xa5);oversized_copies++;
   if(!first_delta){first_delta=delta;first_n=n;first_offset=p+17;first_changed=(unsigned char)bytes[p+17];}
  }
 }
 assert(cases==272 && oversized_copies==136);assert(named_overwrites>0);
 printf("named_overwrites=%u; first_named_delta=%u; first_named_username_length=%u; topic_offset=%zu; ",named_overwrites,first_named_delta,first_named_n,topic);
 printf("cases=%u; oversized_copies=%u; first_delta=%u; first_username_length=%u; first_changed_context_offset=%zu; first_changed_value=%u; original body returned success after writing beyond the password array\n",cases,oversized_copies,first_delta,first_n,first_offset,first_changed);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',run/'mqtt__mqtt_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mqtt/mqtt_client.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');counts={k:int(n) for k,n in re.findall(r'(cases|oversized_copies|first_delta|first_username_length|first_changed_context_offset|first_changed_value|named_overwrites|first_named_delta|first_named_username_length|topic_offset)=(\d+);',(w/'run.log').read_text())};assert len(counts)==10;counts.update(actual_source_bodies=True,omitted_definitions=[],scope='GCC x86_64 object-representation alias diagnostic; ASan/UBSan do not flag intra-object overwrite; no production fix');v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
