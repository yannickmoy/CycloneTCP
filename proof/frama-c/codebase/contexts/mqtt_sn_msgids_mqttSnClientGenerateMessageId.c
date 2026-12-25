#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed bool/index widths");
void proofEvaGeneratedEntry(void) {
 MqttSnClientContext context;
 uint16_t old=Frama_C_interval(0,65535);context.msgId=old;
 uint16_t result=mqttSnClientGenerateMessageId(&context);
 /*@ assert arbitrary: result==(old<65535 ? old+1 : 1); */
 /*@ assert stored: context.msgId==result; */
 /*@ assert nonzero: 1<=result<=65535; */
 /*@ assert initialized: \initialized(&context.msgId); */
 uint16_t previous=result;result=mqttSnClientGenerateMessageId(&context);
 /*@ assert repeated: result==(previous<65535 ? previous+1 : 1) && context.msgId==result; */
 context.msgId=0;result=mqttSnClientGenerateMessageId(&context);
 /*@ assert first: result==1 && context.msgId==1; */
 context.msgId=65534;result=mqttSnClientGenerateMessageId(&context);
 /*@ assert maximum: result==65535 && context.msgId==65535; */
 result=mqttSnClientGenerateMessageId(&context);
 /*@ assert wrapped: result==1 && context.msgId==1; */
 /*@ assert table_unwritten: !\initialized(&context.msgIdTable[0].ownership); */
 /*@ assert socket_unwritten: !\initialized(&context.socket); */
}
