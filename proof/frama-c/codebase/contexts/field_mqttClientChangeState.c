#include "mqtt/mqtt_client_misc.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 MqttClientContext context;
 MqttClientState state = (MqttClientState) Frama_C_unsigned_long_long_interval(0, UINT_MAX);
 mqttClientChangeState(&context, state);
 /*@ assert exact_state: context.state == state; */
 /*@ assert unwritten_payload: !\initialized(&context.buffer[0]); */
 /*@ assert unwritten_socket: !\initialized(&context.socket); */
 mqttClientChangeState(&context, MQTT_CLIENT_STATE_DISCONNECTED);
 /*@ assert disconnected: context.state == MQTT_CLIENT_STATE_DISCONNECTED; */
 mqttClientChangeState(&context, (MqttClientState) UINT_MAX);
 /*@ assert upper_boundary: context.state == UINT_MAX; */
}
