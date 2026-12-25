#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(MqttSnGwInfo)==1 && _Alignof(MqttSnGwInfo)==1 && sizeof(size_t)==8,"Reviewed byte header and 64-bit length");
void proofEvaGeneratedEntry(void) {
 MqttSnMessage message;uint8_t id;const uint8_t *address;size_t length;error_t result;
 message.pos=0;message.length=0;result=mqttSnParseGwInfo(&message,NULL,NULL,NULL);
 /*@ assert empty: result==ERROR_INVALID_LENGTH; */
 message.pos=sizeof message.buffer;message.length=message.pos;result=mqttSnParseGwInfo(&message,&id+1,&address+1,&length+1);
 /*@ assert empty_endpoint: result==ERROR_INVALID_LENGTH; */
 /*@ assert unwritten: !\initialized(&id) && !\initialized(&address) && !\initialized(&length); */
 uint8_t byte=Frama_C_interval(0,255);size_t declared=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 message.pos=1;message.length=declared;message.buffer[1]=byte;
 if(declared<1)result=mqttSnParseGwInfo(&message,&id,&address,&length);
 else if(declared==1)result=mqttSnParseGwInfo(&message,&id,&address,&length);
 else result=mqttSnParseGwInfo(&message,&id,&address,&length);
 /*@ assert status: result==(declared==1?ERROR_INVALID_LENGTH:NO_ERROR); */
 /*@ assert id_value: declared!=1 ==> id==byte; */
 /*@ assert address_value: declared!=1 ==> address==&message.buffer[2]; */
 /*@ assert length_value: declared!=1 ==> length==(size_t)(declared-2); */
 /*@ assert outputs_initialized: declared!=1 ==> \initialized(&id) && \initialized(&address) && \initialized(&length); */
 /*@ assert payload_unread: !\initialized(&message.buffer[2]); */
 /*@ assert metadata: message.pos==1 && message.length==declared; */
 message.length=0;
 result=mqttSnParseGwInfo(&message,&message.buffer[1],&address,&message.pos);
 /*@ assert alias_result: result==NO_ERROR && message.buffer[1]==byte && address==&message.buffer[2]; */
 /*@ assert alias_length: message.pos==SIZE_MAX-1 && message.length==0; */
 message.pos=sizeof message.buffer-1;message.length=SIZE_MAX;message.buffer[message.pos]=255;
 result=mqttSnParseGwInfo(&message,&id,&address,&length);
 /*@ assert final_id: result==NO_ERROR && id==255; */
 /*@ assert final_pointer: address==&message.buffer[0]+sizeof(message.buffer); */
 /*@ assert final_length: length==SIZE_MAX-sizeof(message.buffer); */
}
