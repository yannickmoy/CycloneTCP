#include "mqtt/mqtt_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofCallbackA(MqttClientContext *context, const char_t *topic, const uint8_t *message, size_t length, bool_t dup, MqttQosLevel qos, bool_t retain, uint16_t packetId);
void proofCallbackB(MqttClientContext *context, const char_t *topic, const uint8_t *message, size_t length, bool_t dup, MqttQosLevel qos, bool_t retain, uint16_t packetId);
void proofEvaGeneratedEntry(void) {
 MqttClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);context.packetId=saved;
 MqttClientPublishCallback callback=Frama_C_interval(0,1) ? proofCallbackA : proofCallbackB;
 error_t error=mqttClientRegisterPublishCallback(NULL,callback);
 /*@ assert null_context_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert old_field_unwritten: !\initialized(&context.callbacks.publishCallback); */
 error=mqttClientRegisterPublishCallback(&context,NULL);
 /*@ assert null_callback_stored: error == NO_ERROR && context.callbacks.publishCallback == \null; */
 error=mqttClientRegisterPublishCallback(&context,callback);
 /*@ assert selected_callback_stored: error == NO_ERROR && context.callbacks.publishCallback == callback; */
 /*@ assert callback_initialized: \initialized(&context.callbacks.publishCallback); */
 error=mqttClientRegisterPublishCallback(&context,proofCallbackB);
 /*@ assert replacement_stored: error == NO_ERROR && context.callbacks.publishCallback == proofCallbackB; */
 /*@ assert marker_preserved: context.packetId == saved; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
}
