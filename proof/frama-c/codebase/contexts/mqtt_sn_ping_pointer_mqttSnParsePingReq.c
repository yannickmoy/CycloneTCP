#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 MqttSnMessage message;const char_t *output;size_t cap=sizeof message.buffer;
 size_t pos=Frama_C_unsigned_long_long_interval(0,sizeof message.buffer);message.pos=pos;
 error_t result=mqttSnParsePingReq(&message,&output);
 /*@ assert result: result==NO_ERROR; */
 /*@ assert exact: output==(const char_t *)(message.buffer+pos); */
 /*@ assert output_initialized: \initialized(&output); */
 /*@ assert metadata: message.pos==pos; */
 /*@ assert length_unread: !\initialized(&message.length); */
 /*@ assert buffer_unread: !\initialized(&message.buffer[0]); */
 message.pos=cap;result=mqttSnParsePingReq(&message,&output);
 /*@ assert one_past: result==NO_ERROR && output==(const char_t *)(message.buffer+cap); */
 message.pos=0;message.length=SIZE_MAX;result=mqttSnParsePingReq(&message,&output);
 /*@ assert zero: result==NO_ERROR && output==(const char_t *)message.buffer; */
 /*@ assert length_preserved: message.length==SIZE_MAX; */
}
