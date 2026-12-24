#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void)
{
 MqttSnMessage message; MqttSnFlags flags;
 char text[4]; uint8_t data[MQTT_SN_MAX_MSG_SIZE];
 flags.all=Frama_C_unsigned_char_interval(0,255);
 Frama_C_make_unknown(text,sizeof(text));text[3]=0;
 Frama_C_make_unknown((char *)data,sizeof(data));
 mqttSnFormatPublish(&message,flags,Frama_C_interval(0,65535),Frama_C_interval(0,65535),
    Frama_C_interval(0,1)?text:NULL,data,
    Frama_C_interval(0,MQTT_SN_MAX_MSG_SIZE-sizeof(MqttSnPublish)-sizeof(MqttSnExtHeader)));
}
