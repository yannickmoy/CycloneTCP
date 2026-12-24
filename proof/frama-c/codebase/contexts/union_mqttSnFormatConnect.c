#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void)
{
 MqttSnMessage message; MqttSnFlags flags;
 char text[MQTT_SN_MAX_MSG_SIZE-sizeof(MqttSnConnect)-sizeof(MqttSnExtHeader)+1];
 flags.all=Frama_C_unsigned_char_interval(0,255);
 Frama_C_make_unknown(text,sizeof(text)); text[sizeof(text)-1]=0;
 mqttSnFormatConnect(&message,flags, Frama_C_interval(0,65535),text);
}
