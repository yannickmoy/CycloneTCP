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
 result=mqttSnClientDiscardMessageId(&context,key);
 /*@ assert empty: result==ERROR_NOT_FOUND; */
 /*@ assert inactive_id_unwritten: !\initialized(&context.msgIdTable[0].msgId); */
 context.msgIdTable[0].ownership=INT_MIN;context.msgIdTable[0].msgId=key;
 context.msgIdTable[1].ownership=-1;context.msgIdTable[1].msgId=key;
 result=mqttSnClientDiscardMessageId(&context,key);
 /*@ assert removed_first: result==NO_ERROR && context.msgIdTable[0].ownership==FALSE && context.msgIdTable[0].msgId==0; */
 /*@ assert duplicate_preserved: context.msgIdTable[1].ownership==-1 && context.msgIdTable[1].msgId==key; */
 /*@ assert middle_unwritten: !\initialized(&context.msgIdTable[2].msgId); */
 result=mqttSnClientDiscardMessageId(&context,key);
 /*@ assert removed_second: result==NO_ERROR && context.msgIdTable[1].ownership==FALSE && context.msgIdTable[1].msgId==0; */
 result=mqttSnClientDiscardMessageId(&context,key);
 /*@ assert gone: result==ERROR_NOT_FOUND; */
 context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership=INT_MAX;
 context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId=0;
 result=mqttSnClientDiscardMessageId(&context,0);
 /*@ assert last_zero: result==NO_ERROR && context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership==FALSE && context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId==0; */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
}
