#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed signed ownership");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;
 uint16_t key=Frama_C_interval(0,65535);
 /*@ loop unroll MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
     loop invariant 0 <= i <= MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
     loop invariant \forall integer j; 0 <= j < i ==> context.msgIdTable[j].ownership == 0;
     loop invariant \forall integer j; 0 <= j < i ==> \initialized(&context.msgIdTable[j].ownership);
     loop assigns i,context.msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership;
     loop variant MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-i;
 */
 for(unsigned i=0;i<MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;i++)context.msgIdTable[i].ownership=0;
 error_t result;
 result=mqttSnClientStoreMessageId(&context,key);
 /*@ assert inserted: result==NO_ERROR && context.msgIdTable[0].ownership==TRUE && context.msgIdTable[0].msgId==key; */
 /*@ assert initialized: \initialized(&context.msgIdTable[0].msgId); */
 /*@ assert other_id_unwritten: !\initialized(&context.msgIdTable[1].msgId); */
 result=mqttSnClientStoreMessageId(&context,key);
 /*@ assert duplicate: result==NO_ERROR && context.msgIdTable[0].msgId==key; */
 /*@ assert duplicate_no_second: context.msgIdTable[1].ownership==0 && !\initialized(&context.msgIdTable[1].msgId); */
 /*@ loop unroll MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
     loop invariant 0 <= i <= MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
     loop invariant \forall integer j; 0 <= j < i ==> context.msgIdTable[j].ownership == INT_MIN;
     loop invariant \forall integer j; 0 <= j < i ==> \initialized(&context.msgIdTable[j].ownership);
     loop invariant \forall integer j; 0 <= j < i ==> context.msgIdTable[j].msgId == 7;
     loop invariant \forall integer j; 0 <= j < i ==> \initialized(&context.msgIdTable[j].msgId);
     loop assigns i,context.msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership,context.msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId;
     loop variant MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-i;
 */
 for(unsigned i=0;i<MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;i++){context.msgIdTable[i].ownership=INT_MIN;context.msgIdTable[i].msgId=7;}
 result=mqttSnClientStoreMessageId(&context,8);
 /*@ assert full: result==ERROR_OUT_OF_RESOURCES; */
 /*@ assert full_unchanged: context.msgIdTable[0].ownership==INT_MIN && context.msgIdTable[0].msgId==7; */
 result=mqttSnClientStoreMessageId(&context,7);
 /*@ assert full_existing: result==NO_ERROR && context.msgIdTable[0].ownership==INT_MIN; */
 context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership=0;
 result=mqttSnClientStoreMessageId(&context,0);
 /*@ assert last_zero: result==NO_ERROR && context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership==TRUE && context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId==0; */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
}
