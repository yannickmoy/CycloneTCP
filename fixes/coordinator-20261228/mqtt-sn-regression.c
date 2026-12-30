#include "mqtt_sn/mqtt_sn_client.h"
#include "mqtt_sn/mqtt_sn_client_message.h"
#include "mqtt_sn/mqtt_sn_client_transport.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>

static error_t sendResult;
static unsigned sendCalls;
static size_t packetLen;
static uint8_t packet[MQTT_SN_MAX_MSG_SIZE];
error_t __wrap_mqttSnClientSendDatagram(MqttSnClientContext *c,
   const void *data, size_t length)
{
   assert(data == c->message.buffer && length <= sizeof(packet));
   memcpy(packet, data, length); packetLen = length; sendCalls++;
   return sendResult;
}
int main(void)
{
   unsigned long calls = 0;
   const error_t errors[] = {NO_ERROR, ERROR_WOULD_BLOCK, ERROR_FAILURE};
   for(unsigned which = 0; which < 2; which++)
   for(unsigned id = 1; id <= 65535; id++)
   for(unsigned status = 0; status < 3; status++)
   {
      MqttSnClientContext c; memset(&c, 0, sizeof(c));
      MqttSnPredefinedTopic table = {.topicName = "sensor", .topicId = id};
      c.predefinedTopicTable = &table; c.predefinedTopicTableSize = 1;
      c.msgId = 0x1234; c.message.length = 2;
      c.message.buffer[0] = 2; c.message.buffer[1] = MQTT_SN_MSG_TYPE_PINGRESP;
      sendResult = errors[status]; sendCalls = 0; systemTicks = 12345;
      error_t e = which ? mqttSnClientSendUnsubscribe(&c, "sensor") :
         mqttSnClientSendSubscribe(&c, "sensor", MQTT_SN_QOS_LEVEL_1);
      assert(e == sendResult && sendCalls == 1 && packetLen == 7);
      assert(packet[0] == 7 && packet[1] == (which ? MQTT_SN_MSG_TYPE_UNSUBSCRIBE : MQTT_SN_MSG_TYPE_SUBSCRIBE));
      assert((packet[2] & 3) == MQTT_SN_PREDEFINED_TOPIC_ID);
      assert(packet[3] == 0x12 && packet[4] == 0x34);
      assert((unsigned)packet[5] * 256 + packet[6] == id);
      assert(c.state == MQTT_SN_CLIENT_STATE_SENDING_REQ && c.msgType == packet[1]);
      assert(c.retransmitStartTime == systemTicks && c.keepAliveTimestamp == systemTicks);
      calls++;
   }
   for(unsigned which = 0; which < 2; which++)
   {
      const char *names[] = {"ab", "sensor"};
      for(unsigned n = 0; n < 2; n++)
      {
         MqttSnClientContext c; memset(&c, 0, sizeof(c)); c.msgId = 3;
         sendResult = NO_ERROR; sendCalls = 0;
         error_t e = which ? mqttSnClientSendUnsubscribe(&c, names[n]) :
            mqttSnClientSendSubscribe(&c, names[n], MQTT_SN_QOS_LEVEL_0);
         assert(e == NO_ERROR && sendCalls == 1);
         assert(packetLen == (n ? 11 : 7));
         assert((packet[2] & 3) == (n ? MQTT_SN_NORMAL_TOPIC_NAME : MQTT_SN_SHORT_TOPIC_NAME));
         assert(memcmp(packet + 5, names[n], n ? 6 : 2) == 0); calls++;
      }
   }
   printf("MQTT-SN regression calls=%lu\n", calls);
   return 0;
}
