#include "mqtt/mqtt_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 MqttClientContext context;
 error_t error=mqttClientSetPacketId(NULL,17);
 /*@ assert null_rejected: error == ERROR_INVALID_PARAMETER; */
 error=mqttClientSetPacketId(&context+1,0);
 /*@ assert one_past_zero_rejected: error == ERROR_INVALID_PARAMETER; */
 error=mqttClientSetPacketId(&context,0);
 /*@ assert zero_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert rejection_leaves_unwritten: !\initialized(&context.packetId); */
 uint16_t old=Frama_C_interval(0,65535);
 uint16_t value=Frama_C_interval(1,65535);
 uint8_t marker=Frama_C_interval(0,255);
 context.subAckReturnCode=marker;
 context.packetId=old;
 error=mqttClientSetPacketId(&context,value);
 /*@ assert actual_update: error == NO_ERROR && context.packetId == (old > 1 ? value-1 : 65535); */
 /*@ assert field_initialized: \initialized(&context.packetId); */
 /*@ assert marker_preserved: context.subAckReturnCode == marker; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert callback_unwritten: !\initialized(&context.callbacks.publishCallback); */
 context.packetId=0;
 error=mqttClientSetPacketId(&context,17);
 /*@ assert old_zero_requested_17: error == NO_ERROR && context.packetId == 65535; */
 context.packetId=1;
 error=mqttClientSetPacketId(&context,17);
 /*@ assert old_one_requested_17: error == NO_ERROR && context.packetId == 65535; */
 context.packetId=2;
 error=mqttClientSetPacketId(&context,17);
 /*@ assert old_two_requested_17: error == NO_ERROR && context.packetId == 16; */
 error=mqttClientSetPacketId(&context,0);
 /*@ assert zero_preserves_stored: error == ERROR_INVALID_PARAMETER && context.packetId == 16; */
 error=mqttClientSetPacketId(&context,1);
 /*@ assert requested_one: error == NO_ERROR && context.packetId == 0; */
}
