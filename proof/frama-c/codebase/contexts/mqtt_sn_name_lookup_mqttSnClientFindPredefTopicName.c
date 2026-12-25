#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(MQTT_SN_CLIENT_TOPIC_TABLE_SIZE==10 && MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN==32 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed table profile");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;uint16_t result,id=(uint16_t)Frama_C_interval(0,65535);
 result=mqttSnClientFindPredefTopicName(NULL,NULL);
 /*@ assert absent_null: result==0; */
 result=mqttSnClientFindPredefTopicName(&context+1,NULL);
 /*@ assert absent_one_past: result==0; */
 char_t query[3]={'b',0,0};
 context.predefinedTopicTableSize=0;
 result=mqttSnClientFindPredefTopicName(&context,query+3);
 /*@ assert empty_count: result==0; */
 /*@ assert pointer_unread: !\initialized(&context.predefinedTopicTable); */
 MqttSnPredefinedTopic entries[3];char_t a[2]={'a',0},b[3]={'x','b',0};
 context.predefinedTopicTable=entries;context.predefinedTopicTableSize=UINT32_MAX;entries[0].topicName=query;entries[0].topicId=id;
 result=mqttSnClientFindPredefTopicName(&context,query);
 /*@ assert full_count_first: result==id; */
 /*@ assert suffix_unread: !\initialized(&entries[1].topicName) && !\initialized(&entries[1].topicId); */
 context.predefinedTopicTableSize=3;entries[0].topicName=a;entries[1].topicName=b+1;entries[1].topicId=id;entries[2].topicName=b+1;
 result=mqttSnClientFindPredefTopicName(&context,query);
 /*@ assert first_duplicate: result==id; */
 /*@ assert duplicate_id_unread: !\initialized(&entries[2].topicId); */
 result=mqttSnClientFindPredefTopicName(&context,b+1);
 /*@ assert suffix_alias: result==id; */
 entries[1].topicName=a;entries[2].topicName=a;
 result=mqttSnClientFindPredefTopicName(&context,query);
 /*@ assert no_match: result==0; */
 /*@ assert names_frame: a[0]=='a' && b[0]=='x' && b[1]=='b' && query[0]=='b'; */
 /*@ assert state_unread: !\initialized(&context.state); */
}
