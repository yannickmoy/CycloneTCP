"""Check MQTT-SN message counters and duplicate detection over complete uint16 domains."""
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
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed signed ownership");
static unsigned calls;
int main(void) {
 MqttSnClientContext context,expected;uint16_t result;
 for(unsigned old=0;old<=65535;old++) {
  memset(&context,old%256,sizeof context);context.msgId=old;memcpy(&expected,&context,sizeof context);
  unsigned next=(old%65535)+1;expected.msgId=next;
  result=mqttSnClientGenerateMessageId(&context);calls++;
  assert(result==next);assert(memcmp(&context,&expected,sizeof context)==0);
 }
 const int owners[]={0,-1,1,2,INT_MIN,INT_MAX,-42,42};
 for(unsigned choice=0;choice<sizeof owners/sizeof owners[0];choice++) {
  memset(&context,choice*31,sizeof context);
  for(unsigned i=0;i<MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;i++)context.msgIdTable[i].ownership=0;
  context.msgIdTable[0].ownership=owners[choice];context.msgIdTable[0].msgId=7;
  context.msgIdTable[1].ownership=owners[choice];context.msgIdTable[1].msgId=7;
  context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership=owners[choice];context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId=65535;
  memcpy(&expected,&context,sizeof context);
  for(unsigned key=0;key<=65535;key++) {
   unsigned count=0;
   for(unsigned j=0;j<MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;j++)if(context.msgIdTable[j].ownership!=0 && context.msgIdTable[j].msgId==key)count++;
   bool_t found=mqttSnClientIsDuplicateMessageId(&context,(uint16_t)key);calls++;
   assert(found==(count>0?TRUE:FALSE));assert(memcmp(&context,&expected,sizeof context)==0);
  }
 }
 context.msgIdTable[0].ownership=-1;context.msgIdTable[0].msgId=0;memcpy(&expected,&context,sizeof context);
 assert(mqttSnClientIsDuplicateMessageId(&context,0)==TRUE);calls++;
 assert(mqttSnClientIsDuplicateMessageId(&context,8)==FALSE);calls++;
 assert(memcmp(&context,&expected,sizeof context)==0);
 assert(calls==589826);printf("calls=%u; full uint16 counter/key domains, modulo counter oracle, signed ownership boundaries and complete context frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':589826,'scope':'Actual counter and duplicate bodies; complete uint16 old counters and keys, eight signed ownership values, modulo/occurrence-count oracles and full context frames.'});print((out/'run.log').read_text())
