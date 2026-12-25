"""Check actual MQTT-SN name lookups against a reverse first-match bytewise oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(MQTT_SN_CLIENT_TOPIC_TABLE_SIZE==10 && MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN==32 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed table profile");
static unsigned long calls;
static int equal(const char *a,const char *b){size_t k=0;while(a[k] && b[k]){if((unsigned char)a[k]!=(unsigned char)b[k])return 0;k++;}return a[k]==b[k];}
static uint16_t embedded(const MqttSnClientContext *c,const char *name){uint16_t answer=0;if(name)for(unsigned j=10;j>0;j--)if(equal(c->topicTable[j-1].topicName,name))answer=c->topicTable[j-1].topicId;return answer;}
static uint16_t predefined(const MqttSnClientContext *c,const char *name){uint16_t answer=0;if(name)for(unsigned j=c->predefinedTopicTableSize;j>0;j--)if(equal(c->predefinedTopicTable[j-1].topicName,name))answer=c->predefinedTopicTable[j-1].topicId;return answer;}
int main(void){
 MqttSnClientContext context,before;char query[34],savedQuery[34];
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned length=0;length<=32;length++)for(unsigned placement=0;placement<=10;placement++)for(unsigned duplicate=0;duplicate<2;duplicate++)for(unsigned mode=0;mode<3;mode++){
  memset(&context,pattern,sizeof context);memset(query,pattern,sizeof query);for(unsigned j=0;j<length;j++)query[j]=(char)(1+(pattern+j)%255);query[length]=0;
  for(unsigned j=0;j<10;j++){context.topicTable[j].topicName[0]='!';context.topicTable[j].topicName[1]=0;context.topicTable[j].topicId=(uint16_t)(pattern*257+j);}
  if(placement<10){memcpy(context.topicTable[placement].topicName,query,length+1);if(duplicate)memcpy(context.topicTable[(placement+1)%10].topicName,query,length+1);}
  const char *name=mode?context.topicTable[placement%10].topicName:query;if(mode==2 && *name)name++;
  uint16_t expected=embedded(&context,name);memcpy(&before,&context,sizeof context);memcpy(savedQuery,query,sizeof query);
  assert(mqttSnClientFindTopicName(&context,name)==expected);calls++;assert(memcmp(&context,&before,sizeof context)==0);assert(memcmp(query,savedQuery,sizeof query)==0);
 }
 MqttSnPredefinedTopic entries[7],oldEntries[7];char names[7][34],oldNames[7][34];unsigned counts[]={0,1,3,7};
 for(unsigned ci=0;ci<4;ci++)for(unsigned pattern=0;pattern<256;pattern++)for(unsigned length=0;length<=32;length++)for(unsigned placement=0;placement<=counts[ci];placement++)for(unsigned duplicate=0;duplicate<2;duplicate++)for(unsigned mode=0;mode<3;mode++){
  unsigned n=counts[ci];memset(&context,pattern,sizeof context);memset(entries,pattern,sizeof entries);memset(names,pattern,sizeof names);memset(query,pattern,sizeof query);for(unsigned j=0;j<length;j++)query[j]=(char)(1+(pattern+j)%255);query[length]=0;
  context.predefinedTopicTableSize=n;context.predefinedTopicTable=n?entries:(mode==0?NULL:entries+7);
  for(unsigned j=0;j<7;j++){names[j][0]='!';names[j][1]=0;entries[j].topicName=names[j];entries[j].topicId=(uint16_t)(pattern*257+j);}
  if(placement<n){memcpy(names[placement],query,length+1);if(duplicate)memcpy(names[(placement+1)%n],query,length+1);}
  const char *name=mode?names[placement%7]:query;if(mode==2 && *name)name++;
  uint16_t expected=predefined(&context,name);memcpy(&before,&context,sizeof context);memcpy(oldEntries,entries,sizeof entries);memcpy(oldNames,names,sizeof names);memcpy(savedQuery,query,sizeof query);
  assert(mqttSnClientFindPredefTopicName(&context,name)==expected);calls++;assert(memcmp(&context,&before,sizeof context)==0);assert(memcmp(entries,oldEntries,sizeof entries)==0);assert(memcmp(names,oldNames,sizeof names)==0);assert(memcmp(query,savedQuery,sizeof query)==0);
 }
 MqttSnPredefinedTopic fullIds[10],savedFullIds[10];
 for(uint32_t id=0;id<65536;id++)for(unsigned placement=0;placement<10;placement++){
  memset(&context,id%256,sizeof context);memset(fullIds,id%256,sizeof fullIds);
  for(unsigned j=0;j<10;j++){context.topicTable[j].topicName[0]=j==placement?'b':'a';context.topicTable[j].topicName[1]=0;context.topicTable[j].topicId=(uint16_t)id;fullIds[j].topicName=j==placement?"b":"a";fullIds[j].topicId=(uint16_t)id;}
  context.predefinedTopicTable=fullIds;context.predefinedTopicTableSize=placement==0?UINT32_MAX:placement+1;memcpy(&before,&context,sizeof context);memcpy(savedFullIds,fullIds,sizeof fullIds);
  assert(mqttSnClientFindTopicName(&context,"b")==id);calls++;assert(mqttSnClientFindPredefTopicName(&context,"b")==id);calls++;
  assert(memcmp(&context,&before,sizeof context)==0);assert(memcmp(fullIds,savedFullIds,sizeof fullIds)==0);
 }
 assert(mqttSnClientFindTopicName(NULL,NULL)==0);calls++;assert(mqttSnClientFindTopicName(&context+1,NULL)==0);calls++;
 assert(mqttSnClientFindPredefTopicName(NULL,NULL)==0);calls++;assert(mqttSnClientFindPredefTopicName(&context+1,NULL)==0);calls++;
 static const MqttSnClientContext readonly={.topicTable={{.topicName="b",.topicId=65535}},.predefinedTopicTableSize=0};
 assert(mqttSnClientFindTopicName((MqttSnClientContext *)&readonly,"b")==65535);calls++;
 assert(mqttSnClientFindPredefTopicName((MqttSnClientContext *)&readonly,query+34)==0);calls++;
 for(unsigned mode=0;mode<2;mode++){
  MqttSnClientContext prefix;prefix.topicTable[0].topicName[0]=0;prefix.topicTable[0].topicId=mode?65535:0;
  assert(mqttSnClientFindTopicName(&prefix,"")==prefix.topicTable[0].topicId);calls++;
  MqttSnPredefinedTopic first={.topicName="",.topicId=mode?65535:0};prefix.predefinedTopicTable=&first;prefix.predefinedTopicTableSize=UINT32_MAX;
  assert(mqttSnClientFindPredefTopicName(&prefix,"")==first.topicId);calls++;
 }
 MqttSnClientContext empty;empty.predefinedTopicTableSize=0;
 assert(mqttSnClientFindPredefTopicName(&empty,query+34)==0);calls++;
 assert(mqttSnClientFindPredefTopicName(&empty,NULL)==0);calls++;
 assert(calls==2628620UL);printf("actual_calls=%lu; reverse first-match oracle, full uint16 IDs, prefix-only init, name aliases and whole byte frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':2628620,'scope':'Actual two production bodies; reverse first-match oracle over bytewise string equality; lengths 0..32, all octet patterns, all uint16 IDs, duplicate/self/suffix queries, prefix-only initialized and read-only contexts, full context/table/string frames.'});print((out/'run.log').read_text())
