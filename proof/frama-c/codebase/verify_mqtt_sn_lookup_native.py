"""Check actual MQTT-SN ID lookups against reverse-walk pointer selection."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed count and index");
static unsigned calls;
int main(void) {
 MqttSnClientContext context,before;MqttSnPredefinedTopic entries[7],oldEntries[7];char payload[7];
 const char *actual,*expected;
 memset(&context,0xa5,sizeof context);memset(entries,0x5a,sizeof entries);
 memcpy(&before,&context,sizeof context);
 assert(mqttSnClientFindTopicId(NULL,0)==NULL);calls++;
 assert(mqttSnClientFindTopicId(&context+1,0)==NULL);calls++;
 assert(mqttSnClientFindPredefTopicId(NULL,0)==NULL);calls++;
 assert(mqttSnClientFindPredefTopicId(&context+1,0)==NULL);calls++;
 assert(memcmp(&context,&before,sizeof context)==0);
 for(unsigned pattern=0;pattern<3;pattern++) {
  for(unsigned i=0;i<MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;i++)context.topicTable[i].topicId=pattern==0?(uint16_t)i:pattern==1?7:(uint16_t)(65535-i);
  memcpy(&before,&context,sizeof context);
  for(unsigned key=0;key<=65535;key++) {
   expected=NULL;
   if(key)for(unsigned j=MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;j>0;j--)if(context.topicTable[j-1].topicId==key)expected=context.topicTable[j-1].topicName;
   actual=mqttSnClientFindTopicId(&context,(uint16_t)key);calls++;assert(actual==expected);
   assert(memcmp(&context,&before,sizeof context)==0);
  }
 }
 const unsigned lengths[]={0,1,3,7};
 for(unsigned choice=0;choice<4;choice++) {
  unsigned n=lengths[choice];context.predefinedTopicTableSize=n;context.predefinedTopicTable=n?entries:NULL;
  for(unsigned i=0;i<7;i++){entries[i].topicId=(uint16_t[]){7,7,9,65535,0,9,65534}[i];entries[i].topicName=i==2?NULL:payload+i+1;}
  memcpy(&before,&context,sizeof context);memcpy(oldEntries,entries,sizeof entries);
  for(unsigned key=0;key<=65535;key++) {
   expected=NULL;
   if(key)for(unsigned j=n;j>0;j--)if(entries[j-1].topicId==key)expected=entries[j-1].topicName;
   actual=mqttSnClientFindPredefTopicId(&context,(uint16_t)key);calls++;assert(actual==expected);
   assert(memcmp(&context,&before,sizeof context)==0);assert(memcmp(entries,oldEntries,sizeof entries)==0);
  }
 }
 context.predefinedTopicTableSize=0;context.predefinedTopicTable=entries+7;memcpy(&before,&context,sizeof context);
 assert(mqttSnClientFindPredefTopicId(&context,65535)==NULL);calls++;assert(memcmp(&context,&before,sizeof context)==0);
 assert(calls==458757);printf("calls=%u; full uint16 keys, first-match oracle, duplicate/NULL/one-past names, complete context/table frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':458757,'scope':'Actual two production bodies, reverse-walk first-match oracle; all uint16 keys across three embedded tables and four predefined sizes, full context and external-table frames.'});print((out/'run.log').read_text())
