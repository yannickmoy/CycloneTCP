#include "mqtt/mqtt_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(MqttVersion)==4 && (MqttVersion)-1>0 && sizeof(MqttTransportProtocol)==4 && (MqttTransportProtocol)-1>0 && sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed unsigned 32-bit enum and time profile");
void proofEvaGeneratedEntry(void) {
 MqttClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);
 context.packetId=saved;
 MqttVersion value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=mqttClientSetVersion(NULL,value);
 /*@ assert null_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert old_field_unwritten: !\initialized(&context.settings.version); */
 error=mqttClientSetVersion(&context,value);
 /*@ assert arbitrary_stored: error == NO_ERROR && context.settings.version == value; */
 /*@ assert field_initialized: \initialized(&context.settings.version); */
 error=mqttClientSetVersion(&context,0);
 /*@ assert zero_stored: error == NO_ERROR && context.settings.version == 0; */
 error=mqttClientSetVersion(&context,UINT32_MAX);
 /*@ assert maximum_stored: error == NO_ERROR && context.settings.version == UINT32_MAX; */
 /*@ assert packet_id_preserved: context.packetId == saved; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert callback_unwritten: !\initialized(&context.callbacks.publishCallback); */
}
