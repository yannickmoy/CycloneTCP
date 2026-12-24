#include "mqtt_sn/mqtt_sn_message.c"
#include <__fc_builtin.h>

/* All topic lengths permitted by the contract, including an empty topic;
 * arbitrary initialized bytes and all flag values. The output starts
 * uninitialized. This context uses separate local objects, not every heap
 * layout or the empty-string alias case allowed by the contract. */
void proofEvaGeneratedEntry(void)
{
   MqttSnMessage message;
   MqttSnFlags flags;
   char topicName[MQTT_SN_MAX_MSG_SIZE - sizeof(MqttSnWillTopic) -
      sizeof(MqttSnExtHeader) + 1];

   flags.all = Frama_C_unsigned_char_interval(0, 255);
   Frama_C_make_unknown(topicName, sizeof(topicName));
   topicName[sizeof(topicName) - 1] = '\0';
   mqttSnFormatWillTopic(&message, flags, topicName);
}
