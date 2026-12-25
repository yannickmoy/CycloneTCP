#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed bool/index widths");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;
 uint16_t key;int choice=Frama_C_interval(0,2);
 if(choice==0)key=Frama_C_interval(0,6);else if(choice==1)key=7;else key=Frama_C_interval(8,65535);
 /*@ loop unroll MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
     loop invariant 0 <= i <= MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;
     loop assigns i,context.msgIdTable[0 .. MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership;
     loop variant MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-i;
 */
 for(unsigned i=0;i<MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE;i++)context.msgIdTable[i].ownership=0;
 bool_t result=mqttSnClientIsDuplicateMessageId(&context,key);
 /*@ assert empty: result==FALSE; */
 /*@ assert inactive_id_unwritten: !\initialized(&context.msgIdTable[0].msgId); */
 bool_t owner=Frama_C_interval(INT_MIN,INT_MAX);
 context.msgIdTable[0].ownership=owner;context.msgIdTable[0].msgId=7;
 result=mqttSnClientIsDuplicateMessageId(&context,key);
 /*@ assert arbitrary_owner: result==((owner!=0 && key==7)?TRUE:FALSE); */
 /*@ assert owner_preserved: context.msgIdTable[0].ownership==owner; */
 context.msgIdTable[1].ownership=-1;context.msgIdTable[1].msgId=7;
 context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].ownership=INT_MIN;
 context.msgIdTable[MQTT_SN_CLIENT_MSG_ID_TABLE_SIZE-1].msgId=65535;
 result=mqttSnClientIsDuplicateMessageId(&context,key);
 /*@ assert duplicate_or_last: result==((key==7 || key==65535)?TRUE:FALSE); */
 result=mqttSnClientIsDuplicateMessageId(&context,65535);
 /*@ assert last: result==TRUE; */
 result=mqttSnClientIsDuplicateMessageId(&context,0);
 /*@ assert zero_absent: result==FALSE; */
 context.msgIdTable[1].msgId=0;
 result=mqttSnClientIsDuplicateMessageId(&context,0);
 /*@ assert zero_can_match: result==TRUE; */
 /*@ assert inactive_middle_id_unwritten: !\initialized(&context.msgIdTable[2].msgId); */
 /*@ assert counter_unwritten: !\initialized(&context.msgId); */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
}
