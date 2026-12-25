#include "mqtt/mqtt_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(MQTT_CLIENT_TLS_SUPPORT==ENABLED && sizeof(MqttClientCallbacks)==10*sizeof(MqttClientConnAckCallback),"Reviewed ten-field TLS-enabled callback layout without padding");
extern void proof_conn_A(MqttClientContext *,uint8_t,uint8_t);
extern void proof_conn_B(MqttClientContext *,uint8_t,uint8_t);
extern void proof_publish_A(MqttClientContext *,const char_t *,const uint8_t *,size_t,bool_t,MqttQosLevel,bool_t,uint16_t);
extern void proof_publish_B(MqttClientContext *,const char_t *,const uint8_t *,size_t,bool_t,MqttQosLevel,bool_t,uint16_t);
extern void proof_ack_A(MqttClientContext *,uint16_t);
extern void proof_ack_B(MqttClientContext *,uint16_t);
extern void proof_ping_A(MqttClientContext *);
extern void proof_ping_B(MqttClientContext *);
extern error_t proof_tls_A(MqttClientContext *,TlsContext *);
extern error_t proof_tls_B(MqttClientContext *,TlsContext *);
void proofEvaGeneratedEntry(void) {
 MqttClientContext context;MqttClientCallbacks callbacks;error_t result;
 result=mqttClientRegisterCallbacks(NULL,NULL);
 /*@ assert both_null: result==ERROR_INVALID_PARAMETER; */
 result=mqttClientRegisterCallbacks(NULL,&callbacks);
 /*@ assert null_context: result==ERROR_INVALID_PARAMETER; */
 /*@ assert source_unread: !\initialized(&callbacks.connAckCallback); */
 result=mqttClientRegisterCallbacks(NULL,&callbacks+1);
 /*@ assert one_past_source: result==ERROR_INVALID_PARAMETER; */
 /*@ assert destination_unwritten: !\initialized(&context.callbacks.connAckCallback); */
 int choice0=Frama_C_interval(0,2);callbacks.connAckCallback=choice0==0?NULL:choice0==1?proof_conn_A:proof_conn_B;
 int choice1=Frama_C_interval(0,2);callbacks.publishCallback=choice1==0?NULL:choice1==1?proof_publish_A:proof_publish_B;
 int choice2=Frama_C_interval(0,2);callbacks.pubAckCallback=choice2==0?NULL:choice2==1?proof_ack_A:proof_ack_B;
 int choice3=Frama_C_interval(0,2);callbacks.pubRecCallback=choice3==0?NULL:choice3==1?proof_ack_A:proof_ack_B;
 int choice4=Frama_C_interval(0,2);callbacks.pubRelCallback=choice4==0?NULL:choice4==1?proof_ack_A:proof_ack_B;
 int choice5=Frama_C_interval(0,2);callbacks.pubCompCallback=choice5==0?NULL:choice5==1?proof_ack_A:proof_ack_B;
 int choice6=Frama_C_interval(0,2);callbacks.subAckCallback=choice6==0?NULL:choice6==1?proof_ack_A:proof_ack_B;
 int choice7=Frama_C_interval(0,2);callbacks.unsubAckCallback=choice7==0?NULL:choice7==1?proof_ack_A:proof_ack_B;
 int choice8=Frama_C_interval(0,2);callbacks.pingRespCallback=choice8==0?NULL:choice8==1?proof_ping_A:proof_ping_B;
 int choice9=Frama_C_interval(0,2);callbacks.tlsInitCallback=choice9==0?NULL:choice9==1?proof_tls_A:proof_tls_B;
 result=mqttClientRegisterCallbacks(&context,&callbacks);
 /*@ assert status: result==NO_ERROR; */
 /*@ assert exact_copy: context.callbacks==callbacks; */
 /*@ assert initialized: \initialized(&context.callbacks); */
 /*@ assert unrelated_unread: !\initialized(&context.state); */
 result=mqttClientRegisterCallbacks(&context,&context.callbacks);
 /*@ assert self_copy: result==NO_ERROR && context.callbacks==callbacks; */
 callbacks.connAckCallback=NULL;
 callbacks.publishCallback=NULL;
 callbacks.pubAckCallback=NULL;
 callbacks.pubRecCallback=NULL;
 callbacks.pubRelCallback=NULL;
 callbacks.pubCompCallback=NULL;
 callbacks.subAckCallback=NULL;
 callbacks.unsubAckCallback=NULL;
 callbacks.pingRespCallback=NULL;
 callbacks.tlsInitCallback=NULL;
 result=mqttClientRegisterCallbacks(&context,&callbacks);
 /*@ assert clear: result==NO_ERROR && context.callbacks.connAckCallback==\null && context.callbacks.publishCallback==\null && context.callbacks.pubAckCallback==\null && context.callbacks.pubRecCallback==\null && context.callbacks.pubRelCallback==\null && context.callbacks.pubCompCallback==\null && context.callbacks.subAckCallback==\null && context.callbacks.unsubAckCallback==\null && context.callbacks.pingRespCallback==\null && context.callbacks.tlsInitCallback==\null; */
}
