#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(MQTT_SN_CLIENT_TOPIC_TABLE_SIZE==10 && MQTT_SN_CLIENT_MAX_TOPIC_NAME_LEN==32 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed table profile");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;uint16_t result,id=(uint16_t)Frama_C_interval(0,65535);
 result=mqttSnClientFindTopicName(NULL,NULL);
 /*@ assert absent_null: result==0; */
 result=mqttSnClientFindTopicName(&context+1,NULL);
 /*@ assert absent_one_past: result==0; */
 char_t query[3]={'b',0,0};
 context.topicTable[0].topicName[0]=0;context.topicTable[0].topicId=id;
 result=mqttSnClientFindTopicName(&context,query+1);
 /*@ assert empty_match: result==id; */
 /*@ assert suffix_unread: !\initialized(&context.topicTable[1].topicName[0]) && !\initialized(&context.topicTable[0].topicName[1]); */
 context.topicTable[0].topicName[0]='a';context.topicTable[0].topicName[1]=0;
 context.topicTable[1].topicName[0]='a';context.topicTable[1].topicName[1]=0;
 context.topicTable[2].topicName[0]='a';context.topicTable[2].topicName[1]=0;
 context.topicTable[3].topicName[0]='a';context.topicTable[3].topicName[1]=0;
 context.topicTable[4].topicName[0]='a';context.topicTable[4].topicName[1]=0;
 context.topicTable[5].topicName[0]='a';context.topicTable[5].topicName[1]=0;
 context.topicTable[6].topicName[0]='a';context.topicTable[6].topicName[1]=0;
 context.topicTable[7].topicName[0]='a';context.topicTable[7].topicName[1]=0;
 context.topicTable[8].topicName[0]='a';context.topicTable[8].topicName[1]=0;
 context.topicTable[9].topicName[0]='a';context.topicTable[9].topicName[1]=0;
 result=mqttSnClientFindTopicName(&context,query);
 /*@ assert no_match: result==0; */
 /*@ assert ids_unread: !\initialized(&context.topicTable[1].topicId); */
 context.topicTable[2].topicName[0]='b';context.topicTable[7].topicName[0]='b';context.topicTable[2].topicId=id;
 result=mqttSnClientFindTopicName(&context,query);
 /*@ assert first_duplicate: result==id; */
 /*@ assert duplicate_id_unread: !\initialized(&context.topicTable[7].topicId); */
 result=mqttSnClientFindTopicName(&context,context.topicTable[7].topicName);
 /*@ assert alias_first: result==id; */
 context.topicTable[2].topicName[0]='x';context.topicTable[2].topicName[1]='b';context.topicTable[2].topicName[2]=0;context.topicTable[7].topicId=id;
 result=mqttSnClientFindTopicName(&context,context.topicTable[2].topicName+1);
 /*@ assert suffix_alias: result==id; */
 /*@ assert name_frame: context.topicTable[2].topicName[0]=='x' && context.topicTable[2].topicName[1]=='b' && context.topicTable[7].topicName[0]=='b'; */
 /*@ assert query_frame: query[0]=='b' && query[1]==0; */
 /*@ assert state_unread: !\initialized(&context.state); */
}
