#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned count/index");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;
 const char *result;
 result=mqttSnClientFindTopicId(NULL,0);
 /*@ assert invalid_null: result==\null; */
 result=mqttSnClientFindTopicId(&context+1,0);
 /*@ assert invalid_one_past: result==\null; */
 /*@ assert unused_socket: !\initialized(&context.socket); */
 uint16_t key;int choice=Frama_C_interval(0,4);
 if(choice==0)key=Frama_C_interval(0,6);
 else if(choice==1)key=7;
 else if(choice==2)key=8;
 else if(choice==3)key=9;
 else key=Frama_C_interval(10,65535);
 /*@ loop unroll MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;
     loop invariant 0 <= i <= MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;
     loop assigns i,context.topicTable[0 .. MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicId;
     loop variant MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-i;
 */
 for(unsigned i=0;i<MQTT_SN_CLIENT_TOPIC_TABLE_SIZE;i++)context.topicTable[i].topicId=0;
 context.topicTable[0].topicId=7;context.topicTable[1].topicId=7;
 context.topicTable[MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicId=65535;
 result=mqttSnClientFindTopicId(&context,key);
 /*@ assert first_duplicate: key==7 ==> result==&context.topicTable[0].topicName[0]; */
 /*@ assert last_entry: key==65535 ==> result==&context.topicTable[MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicName[0]; */
 /*@ assert missing_or_invalid: key!=7 && key!=65535 ==> result==\null; */
 /*@ assert payload_unwritten: !\initialized(&context.topicTable[0].topicName[0]); */
 result=mqttSnClientFindTopicId(&context,7);
 /*@ assert exact_first: result==&context.topicTable[0].topicName[0]; */
 result=mqttSnClientFindTopicId(&context,65535);
 /*@ assert exact_last: result==&context.topicTable[MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicName[0]; */
 result=mqttSnClientFindTopicId(&context,8);
 /*@ assert absent: result==\null; */
 /*@ assert ids_preserved: context.topicTable[0].topicId==7 && context.topicTable[1].topicId==7 && context.topicTable[MQTT_SN_CLIENT_TOPIC_TABLE_SIZE-1].topicId==65535; */
 /*@ assert socket_still_unwritten: !\initialized(&context.socket); */
}
