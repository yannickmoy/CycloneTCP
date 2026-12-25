#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned count/index");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;
 const char *result;
 result=mqttSnClientFindPredefTopicId(NULL,0);
 /*@ assert invalid_null: result==\null; */
 result=mqttSnClientFindPredefTopicId(&context+1,0);
 /*@ assert invalid_one_past: result==\null; */
 /*@ assert unused_socket: !\initialized(&context.socket); */
 uint16_t key;int choice=Frama_C_interval(0,4);
 if(choice==0)key=Frama_C_interval(0,6);
 else if(choice==1)key=7;
 else if(choice==2)key=8;
 else if(choice==3)key=9;
 else key=Frama_C_interval(10,65535);
 context.predefinedTopicTableSize=0;
 result=mqttSnClientFindPredefTopicId(&context,key);
 /*@ assert empty_unwritten_table: result==\null; */
 /*@ assert table_pointer_unwritten: !\initialized(&context.predefinedTopicTable); */
 context.predefinedTopicTable=NULL;
 result=mqttSnClientFindPredefTopicId(&context,7);
 /*@ assert empty_null: result==\null; */
 MqttSnPredefinedTopic entries[3];char payload[1];
 context.predefinedTopicTable=entries+3;
 result=mqttSnClientFindPredefTopicId(&context,65535);
 /*@ assert empty_one_past: result==\null; */
 entries[0].topicId=7;entries[1].topicId=7;entries[2].topicId=9;
 const char *name=payload+Frama_C_interval(0,1);entries[0].topicName=name;entries[2].topicName=NULL;
 context.predefinedTopicTable=entries;context.predefinedTopicTableSize=3;
 result=mqttSnClientFindPredefTopicId(&context,key);
 /*@ assert first_duplicate: key==7 ==> result==name; */
 /*@ assert null_or_missing: key!=7 ==> result==\null; */
 /*@ assert skipped_name_unwritten: !\initialized(&entries[1].topicName); */
 /*@ assert payload_unwritten: !\initialized(&payload[0]); */
 result=mqttSnClientFindPredefTopicId(&context,7);
 /*@ assert exact_first: result==name; */
 result=mqttSnClientFindPredefTopicId(&context,9);
 /*@ assert matched_null: result==\null; */
 result=mqttSnClientFindPredefTopicId(&context,65535);
 /*@ assert absent: result==\null; */
 entries[0].topicId=65535;
 result=mqttSnClientFindPredefTopicId(&context,65535);
 /*@ assert full_width: result==name; */
 /*@ assert table_metadata_preserved: context.predefinedTopicTable==entries && context.predefinedTopicTableSize==3; */
 /*@ assert socket_still_unwritten: !\initialized(&context.socket); */
}
