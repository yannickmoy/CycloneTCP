"""Check MQTT-SN message-ID insertion/removal with complete context frames."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
static unsigned calls;
int main(void) {
 MqttSnClientContext context,expected;error_t result,want;
 for(unsigned mode=0;mode<2;mode++)for(unsigned pattern=0;pattern<4;pattern++)for(unsigned key=0;key<=65535;key++) {
  memset(&context,(key+pattern)%256,sizeof context);
  for(unsigned i=0;i<MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;i++) {
   int owner=0;uint16_t id=7;
   if(pattern==1){owner=INT_MIN;id=i;}
   if(pattern==2){owner=mode==0?(i%2?-1:0):-1;}
   if(pattern==3){owner=mode==0?(i==MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1?0:INT_MAX):(i==MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1?INT_MAX:0);id=mode==0?7:65535;}
   context.msgIdTable[i].ownership=owner;context.msgIdTable[i].msgId=id;
  }
  memcpy(&expected,&context,sizeof context);
  int firstMatch=-1,firstFree=-1;
  for(unsigned j=MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;j>0;j--) {
   if(context.msgIdTable[j-1].ownership==0)firstFree=j-1;
   else if(context.msgIdTable[j-1].msgId==key)firstMatch=j-1;
  }
  if(mode==0) {
   want=NO_ERROR;
   if(firstMatch<0) {
    if(firstFree<0)want=ERROR_OUT_OF_RESOURCES;
    else {expected.msgIdTable[firstFree].ownership=TRUE;expected.msgIdTable[firstFree].msgId=key;}
   }
   result=mqttSnClientStoreMessageId(&context,(uint16_t)key);
  } else {
   want=firstMatch<0?ERROR_NOT_FOUND:NO_ERROR;
   if(firstMatch>=0){expected.msgIdTable[firstMatch].ownership=FALSE;expected.msgIdTable[firstMatch].msgId=0;}
   result=mqttSnClientDiscardMessageId(&context,(uint16_t)key);
  }
  calls++;assert(result==want);assert(memcmp(&context,&expected,sizeof context)==0);
 }
 assert(calls==524288);printf("calls=%u; full uint16 keys, four table patterns per function, reverse first-slot oracle and full context frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':524288,'scope':'Actual insertion/removal bodies; complete uint16 key range across four table patterns per function, reverse first-slot oracle and full context byte frames.'});print((out/'run.log').read_text())
