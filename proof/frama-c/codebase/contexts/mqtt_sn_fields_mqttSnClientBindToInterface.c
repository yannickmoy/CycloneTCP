#include "mqtt_sn/mqtt_sn_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(MqttSnTransportProtocol)==4 && (MqttSnTransportProtocol)-1>0 && sizeof(MqttSnReturnCode)==4 && (MqttSnReturnCode)-1>0,"Reviewed unsigned time/enum widths");
extern void proofPublishA(MqttSnClientContext *,const char_t *,const uint8_t *,size_t,MqttSnQosLevel,bool_t);
extern void proofPublishB(MqttSnClientContext *,const char_t *,const uint8_t *,size_t,MqttSnQosLevel,bool_t);
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;MqttSnClientContext context;uint32_t right;} box;
 MqttSnClientContext *context=&box.context;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.left=marker;box.right=marker;
 uint16_t id=Frama_C_interval(0,65535);context->msgId=id;
 error_t e;
 NetInterface interface;
 e=mqttSnClientBindToInterface(NULL,&interface+1);
 /*@ assert null_context: e==ERROR_INVALID_PARAMETER; */
 /*@ assert old_unwritten: !\initialized(&context->interface); */
 e=mqttSnClientBindToInterface(context,NULL);
 /*@ assert null_interface: e==NO_ERROR && context->interface==\null; */
 /*@ assert initialized: \initialized(&context->interface); */
 e=mqttSnClientBindToInterface(context,&interface);
 /*@ assert live_pointer: e==NO_ERROR && context->interface==&interface; */
 e=mqttSnClientBindToInterface(context,&interface+1);
 /*@ assert one_past: e==NO_ERROR && context->interface==&interface+1; */
 /*@ assert pointee_unwritten: !\initialized(&interface.id); */
 /*@ assert id_preserved: context->msgId==id; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert socket_unwritten: !\initialized(&context->socket); */
 /*@ assert client_id_unwritten: !\initialized(&context->clientId[0]); */
}
