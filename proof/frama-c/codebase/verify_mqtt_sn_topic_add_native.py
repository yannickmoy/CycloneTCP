"""Original topic insertion body with complete byte frames and first-match/free-slot oracles."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();w=a.out.resolve();w.mkdir();native=run/'mqtt_sn__mqtt_sn_client.c/native-command.txt';src=w/'entry.c'
src.write_text(r'''#include "mqtt_sn/mqtt_sn_client.h"
#include "mqtt_sn/mqtt_sn_client_misc.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
struct Fixture {unsigned char before[16];MqttSnClientContext c;unsigned char after[16];};
static unsigned long count;
static void check(unsigned mode,unsigned pos,unsigned id){
 struct Fixture a,expected;memset(&a,(unsigned char)id,sizeof a);char topic[33];unsigned n=1+id%32;memset(topic,'T',n);topic[n]=0;
 for(unsigned i=0;i<10;i++){a.c.topicTable[i].topicName[0]='Q';a.c.topicTable[i].topicName[1]=(char)('0'+i);a.c.topicTable[i].topicName[2]=0;}
 const char *input=topic;unsigned changed=pos;error_t result=NO_ERROR;
 if(mode==0||mode==3){strcpy(a.c.topicTable[pos].topicName,"target");if(pos<9)strcpy(a.c.topicTable[pos+1].topicName,"target");input=mode==3?a.c.topicTable[pos].topicName:"target";}
 if(mode==1||mode==2){for(unsigned i=pos;i<10;i++)a.c.topicTable[i].topicName[0]=0;if(mode==2)input="";}
 if(mode==4){result=ERROR_OUT_OF_RESOURCES;changed=10;}
 if(mode==5){assert(pos>0);strcpy(a.c.topicTable[0].topicName,"Xtarget");for(unsigned i=pos;i<10;i++)a.c.topicTable[i].topicName[0]=0;input=a.c.topicTable[0].topicName+1;}
 memcpy(&expected,&a,sizeof a);
 if(changed<10){if(mode==1||mode==5)strcpy(expected.c.topicTable[changed].topicName,input);expected.c.topicTable[changed].topicId=(uint16_t)id;}
 error_t e=mqttSnClientAddTopic(&a.c,input,(uint16_t)id);assert(e==result);assert(memcmp(&a,&expected,sizeof a)==0);count++;
}
int main(void){
 _Static_assert(MQTT_SN_CLIENT_SUPPORT==ENABLED&&MQTT_SN_CLIENT_DTLS_SUPPORT==ENABLED&&MQTT_SN_CLIENT_TOPIC_TABLE_SIZE==10&&MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN==32,"profile");
 for(unsigned id=0;id<65536;id++){for(unsigned pos=0;pos<10;pos++)for(unsigned mode=0;mode<4;mode++)check(mode,pos,id);check(4,0,id);}
 for(unsigned id=0;id<256;id++)for(unsigned pos=1;pos<10;pos++)check(5,pos,id);
 const MqttSnClientContext ro={.topicTable={{"Q0",0},{"Q1",1},{"Q2",2},{"Q3",3},{"Q4",4},{"Q5",5},{"Q6",6},{"Q7",7},{"Q8",8},{"Q9",9}}};
 assert(mqttSnClientAddTopic((MqttSnClientContext*)&ro,"absent",0)==ERROR_OUT_OF_RESOURCES);count++;
 for(unsigned n=33;n<=1024;n++){char topic[1025];memset(topic,'T',n);topic[n]=0;assert(mqttSnClientAddTopic(NULL,topic,0)==ERROR_INVALID_LENGTH);assert(mqttSnClientAddTopic((MqttSnClientContext*)&ro,topic,65535)==ERROR_INVALID_LENGTH);assert(mqttSnClientAddTopic((MqttSnClientContext*)(&ro+1),topic,0)==ERROR_INVALID_LENGTH);count+=3;}
 printf("cases=%lu\n",count);assert(count==2692257UL);return 0;}
''')
extra={pathlib.Path(__file__),native,src,run/'run-inputs.json',run/'mqtt_sn__mqtt_sn_client.c/config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(src);cmd+=['mqtt_sn/mqtt_sn_client_misc.c','-O1','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'native')];v.command_run(cmd,w,'compile',timeout=120);v.command_run([str(w/'native')],w,'run',timeout=180);log=(w/'run.log').read_text();v.write_json(w/'result.json',{'all_checks_passed':True,'source_cases':2692257,'log':log,'original_target_no_helper_replacements':True,'profile':'MQTT-SN and DTLS enabled; table10, max name32','coverage':'all uint16 IDs x10 slots x4 match/insert/empty/alias modes, all IDs full,256x9 internal substring copies, one readonly full table,992x3 oversized-name context shapes; lengths paired with IDs; whole-frame comparison including canaries'});print(log,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
