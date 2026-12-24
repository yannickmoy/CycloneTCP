#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void)
{
 MqttSnMessage message; MqttSnFlags flags;uint16_t msgId,topicId;MqttSnReturnCode returnCode;
 Frama_C_make_unknown((char *)message.buffer,sizeof(message.buffer));
 message.pos=0;message.length=Frama_C_interval(0,MQTT_SN_MAX_MSG_SIZE);
 mqttSnParseSubAck(&message,&flags,&msgId,&topicId,&returnCode);
}
