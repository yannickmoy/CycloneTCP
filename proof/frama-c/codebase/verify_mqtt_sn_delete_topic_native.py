"""Exercise actual MQTT-SN topic removal against a bitmask/lowest-index oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt_sn__mqtt_sn_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(MQTT_SN_CLIENT_TOPIC_TABLE_SIZE==10 && MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN==32,"Reviewed table profile");
static unsigned equal(const char_t *a,const char_t *b) {
 for(unsigned k=0;k<=32;k++) {if((unsigned char)a[k]!=(unsigned char)b[k])return 0;if(a[k]==0)return 1;}assert(0);return 0;
}
int main(void) {
 MqttSnClientContext context,expected;char_t query[33],savedQuery[33],beforeName[33];unsigned long calls=0;
 for(unsigned length=0;length<=32;length++)for(unsigned seed=0;seed<256;seed++)for(unsigned chosen=0;chosen<=10;chosen++)for(unsigned shape=0;shape<4;shape++)for(unsigned alias=0;alias<3;alias++) {
  memset(&context,seed,sizeof context);memset(query,0,sizeof query);
  for(unsigned k=0;k<length;k++)query[k]=(char_t)((seed+k*31)%255+1);
  for(unsigned j=0;j<10;j++) {
   memset(context.topicTable[j].topicName,0,sizeof context.topicTable[j].topicName);memcpy(context.topicTable[j].topicName,query,length+1);
   context.topicTable[j].topicName[0]=length?(query[0]==1?2:1):'x';if(length==0)context.topicTable[j].topicName[1]=0;
   unsigned match=chosen<10 && (j==chosen || (shape==1 && j==9) || (shape==2 && j>=chosen) || (shape==3 && (j+chosen)%4==0));
   if(match)memcpy(context.topicTable[j].topicName,query,length+1);
   context.topicTable[j].topicId=(uint16_t)(seed*257U+j*8191U);
  }
  const char_t *input=alias?context.topicTable[chosen<10?chosen:9].topicName+(alias==2):query;
  memset(beforeName,0,sizeof beforeName);for(unsigned k=0;k<=32;k++){beforeName[k]=input[k];if(input[k]==0)break;}
  int first=-1;for(unsigned j=0;j<10;j++)if(equal(context.topicTable[j].topicName,beforeName)){first=(int)j;break;}
  memcpy(&expected,&context,sizeof context);memcpy(savedQuery,query,sizeof query);if(first>=0)expected.topicTable[first].topicName[0]=0;
  assert(mqttSnClientDeleteTopic(&context,input)==(first>=0?NO_ERROR:ERROR_NOT_FOUND));calls++;
  assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(query,savedQuery,sizeof query)==0);
 }
 static const MqttSnClientContext readonly={0};
 assert(mqttSnClientDeleteTopic((MqttSnClientContext *)&readonly,"b")==ERROR_NOT_FOUND);calls++;
 assert(mqttSnClientDeleteTopic((MqttSnClientContext *)&readonly,"longer-name")==ERROR_NOT_FOUND);calls++;
 MqttSnClientContext prefix;prefix.topicTable[0].topicName[0]=0;const char_t empty[1]={0};
 assert(mqttSnClientDeleteTopic(&prefix,empty)==NO_ERROR && prefix.topicTable[0].topicName[0]==0);calls++;
 assert(mqttSnClientDeleteTopic(&prefix,prefix.topicTable[0].topicName)==NO_ERROR && prefix.topicTable[0].topicName[0]==0);calls++;
 assert(calls==1115140UL);printf("actual_calls=%lu; first-match bytewise oracle, aliased queries, duplicate/empty names and whole-context frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'mqtt-sn-delete-topic-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==1115140;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Default ten-entry, 32-byte-name profile; lengths 0..32, 256 full context patterns, eleven placement choices, four duplicate patterns and external/self/suffix-aliased query pointers. Independent bounded bytewise first-match oracle; complete context and external-query frames. Actual static-const no-match contexts and prefix-only initialized empty matches. ASan/UBSan.'});print(text)
