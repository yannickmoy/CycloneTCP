#include "mqtt_sn/mqtt_sn_client.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void)
{
 MqttSnClientContext context;
 char topic[MQTT_SN_CLIENT_MAX_WILL_TOPIC_LEN+2];
 uint8_t payload[MQTT_SN_CLIENT_MAX_WILL_PAYLOAD_LEN+1];
 Frama_C_make_unknown(topic,sizeof(topic));topic[sizeof(topic)-1]=0;
 Frama_C_make_unknown((char *)payload,sizeof(payload));
 mqttSnClientSetWillMessage(Frama_C_interval(0,1)?&context:NULL,
    Frama_C_interval(0,1)?topic:NULL,Frama_C_interval(0,1)?payload:NULL,
    Frama_C_interval(0,sizeof(payload)),Frama_C_interval(0,3),Frama_C_interval(0,1));
}
