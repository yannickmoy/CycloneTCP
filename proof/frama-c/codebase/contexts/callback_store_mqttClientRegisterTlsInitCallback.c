#include "mqtt/mqtt_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
error_t proofCallbackA(MqttClientContext *context, TlsContext *tlsContext);
error_t proofCallbackB(MqttClientContext *context, TlsContext *tlsContext);
void proofEvaGeneratedEntry(void) {
 MqttClientContext context;
 uint16_t saved=Frama_C_interval(0,65535);context.packetId=saved;
 MqttClientTlsInitCallback callback=Frama_C_interval(0,1) ? proofCallbackA : proofCallbackB;
 error_t error=mqttClientRegisterTlsInitCallback(NULL,callback);
 /*@ assert null_context_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert old_field_unwritten: !\initialized(&context.callbacks.tlsInitCallback); */
 error=mqttClientRegisterTlsInitCallback(&context+1,NULL);
 /*@ assert one_past_null_callback: error == ERROR_INVALID_PARAMETER; */
 error=mqttClientRegisterTlsInitCallback(&context,NULL);
 /*@ assert null_callback_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert rejection_leaves_unwritten: !\initialized(&context.callbacks.tlsInitCallback); */
 error=mqttClientRegisterTlsInitCallback(&context,callback);
 /*@ assert selected_callback_stored: error == NO_ERROR && context.callbacks.tlsInitCallback == callback; */
 /*@ assert callback_initialized: \initialized(&context.callbacks.tlsInitCallback); */
 error=mqttClientRegisterTlsInitCallback(&context,proofCallbackB);
 /*@ assert replacement_stored: error == NO_ERROR && context.callbacks.tlsInitCallback == proofCallbackB; */
 /*@ assert marker_preserved: context.packetId == saved; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
}
