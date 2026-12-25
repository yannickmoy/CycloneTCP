#include "mqtt/mqtt_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(MqttVersion)==4 && (MqttVersion)-1>0 && sizeof(MqttTransportProtocol)==4 && (MqttTransportProtocol)-1>0 && sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed unsigned 32-bit enum and time profile");
void proofEvaGeneratedEntry(void) {
 MqttClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);
 context.packetId=saved;
 NetInterface interface;
 error_t error=mqttClientBindToInterface(NULL,&interface+1);
 /*@ assert null_context_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert old_field_unwritten: !\initialized(&context.interface); */
 error=mqttClientBindToInterface(&context,NULL);
 /*@ assert null_interface_stored: error == NO_ERROR && context.interface == \null; */
 /*@ assert field_initialized: \initialized(&context.interface); */
 error=mqttClientBindToInterface(&context,&interface);
 /*@ assert live_pointer_stored: error == NO_ERROR && context.interface == &interface; */
 /*@ assert pointee_unwritten: !\initialized(&interface.netContext); */
 error=mqttClientBindToInterface(&context,&interface+1);
 /*@ assert one_past_stored: error == NO_ERROR && context.interface == &interface+1; */
 /*@ assert packet_id_preserved: context.packetId == saved; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert callback_unwritten: !\initialized(&context.callbacks.publishCallback); */
}
