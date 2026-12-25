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
 MqttSnPredefinedTopic table;
 uint_t size=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 e=mqttSnClientSetPredefinedTopics(NULL,&table+1,size);
 /*@ assert null_context: e==ERROR_INVALID_PARAMETER; */
 e=mqttSnClientSetPredefinedTopics(context+1,NULL,UINT32_MAX);
 /*@ assert invalid_without_context_read: e==ERROR_INVALID_PARAMETER; */
 e=mqttSnClientSetPredefinedTopics(context,NULL,1);
 /*@ assert bad_table: e==ERROR_INVALID_PARAMETER; */
 /*@ assert old_table_unwritten: !\initialized(&context->predefinedTopicTable); */
 /*@ assert old_size_unwritten: !\initialized(&context->predefinedTopicTableSize); */
 e=mqttSnClientSetPredefinedTopics(context,NULL,0);
 /*@ assert empty: e==NO_ERROR && context->predefinedTopicTable==\null && context->predefinedTopicTableSize==0; */
 e=mqttSnClientSetPredefinedTopics(context,&table+1,size);
 /*@ assert opaque_table: e==NO_ERROR && context->predefinedTopicTable==&table+1 && context->predefinedTopicTableSize==size; */
 /*@ assert initialized: \initialized(&context->predefinedTopicTable) && \initialized(&context->predefinedTopicTableSize); */
 e=mqttSnClientSetPredefinedTopics(context,&table,UINT32_MAX);
 /*@ assert maximum: e==NO_ERROR && context->predefinedTopicTable==&table && context->predefinedTopicTableSize==UINT32_MAX; */
 /*@ assert pointee_unwritten: !\initialized(&table.topicName) && !\initialized(&table.topicId); */
 /*@ assert id_preserved: context->msgId==id; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert socket_unwritten: !\initialized(&context->socket); */
 /*@ assert client_id_unwritten: !\initialized(&context->clientId[0]); */
}
