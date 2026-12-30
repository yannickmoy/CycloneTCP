#include "mqtt/mqtt_client.h"
#include "mqtt/mqtt_client_misc.h"
#include "mqtt/mqtt_client_packet.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

int main(void)
{
   uint8_t bytes[128], before[128], value8;
   uint16_t value16;
   char_t *text;
   size_t textLen, pos;
   unsigned long calls = 0;
   const size_t positions[] = {0, 1, 2, 31, 32, 63, 64,
      SIZE_MAX - 2, SIZE_MAX - 1, SIZE_MAX};
   const size_t lengths[] = {0, 1, 2, 7, 32, 64, SIZE_MAX - 1, SIZE_MAX};

   for(size_t capacity = 0; capacity <= 64; capacity++)
   for(size_t j = 0; j < sizeof(positions) / sizeof(positions[0]); j++)
   {
      size_t start = positions[j];
      memset(bytes, 0xA5, sizeof(bytes));
      memcpy(before, bytes, sizeof(bytes));
      pos = start;
      error_t e = mqttSerializeByte(bytes, capacity, &pos, 0x37);
      if(start < capacity)
         assert(e == NO_ERROR && pos == start + 1 && bytes[start] == 0x37);
      else
         assert(e == ERROR_BUFFER_OVERFLOW && pos == start &&
            memcmp(bytes, before, sizeof(bytes)) == 0);
      calls++;

      memset(bytes, 0xA5, sizeof(bytes));
      pos = start;
      e = mqttSerializeShort(bytes, capacity, &pos, 0x1234);
      if(start <= capacity && capacity - start >= 2)
         assert(e == NO_ERROR && pos == start + 2 &&
            bytes[start] == 0x12 && bytes[start + 1] == 0x34);
      else
         assert(e == ERROR_BUFFER_OVERFLOW && pos == start &&
            memcmp(bytes, before, sizeof(bytes)) == 0);
      calls++;

      pos = start; value8 = 0x71;
      e = mqttDeserializeByte(bytes, capacity, &pos, &value8);
      if(start < capacity)
         assert(e == NO_ERROR && pos == start + 1 && value8 == bytes[start]);
      else
         assert(e == ERROR_BUFFER_OVERFLOW && pos == start && value8 == 0x71);
      calls++;

      pos = start; value16 = 0x7172;
      e = mqttDeserializeShort(bytes, capacity, &pos, &value16);
      if(start <= capacity && capacity - start >= 2)
         assert(e == NO_ERROR && pos == start + 2 &&
            value16 == (unsigned) bytes[start] * 256 + bytes[start + 1]);
      else
         assert(e == ERROR_BUFFER_OVERFLOW && pos == start && value16 == 0x7172);
      calls++;

      for(size_t k = 0; k < sizeof(lengths) / sizeof(lengths[0]); k++)
      {
         uint8_t input[64]; memset(input, 0x73, sizeof(input));
         size_t length = lengths[k];
         memset(bytes, 0xA5, sizeof(bytes)); pos = start;
         e = mqttSerializeData(bytes, capacity, &pos, input, length);
         if(start <= capacity && length <= capacity - start)
            assert(e == NO_ERROR && pos == start + length &&
               memcmp(bytes + start, input, length) == 0);
         else
            assert(e == ERROR_BUFFER_OVERFLOW && pos == start &&
               memcmp(bytes, before, sizeof(bytes)) == 0);
         calls++;

         memset(bytes, 0xA5, sizeof(bytes)); pos = start;
         e = mqttSerializeString(bytes, capacity, &pos, input, length);
         if(start <= capacity && capacity - start >= 2 &&
            length <= capacity - start - 2)
            assert(e == NO_ERROR && pos == start + length + 2 &&
               bytes[start] == 0 && bytes[start + 1] == length &&
               memcmp(bytes + start + 2, input, length) == 0);
         else
            assert(e == ERROR_BUFFER_OVERFLOW && pos == start &&
               memcmp(bytes, before, sizeof(bytes)) == 0);
         calls++;
      }
   }

   for(unsigned length = 0; length < 64; length++)
   {
      memset(bytes, 0, sizeof(bytes)); bytes[1] = length;
      pos = 0; text = NULL; textLen = 99;
      assert(mqttDeserializeString(bytes, length + 2, &pos, &text, &textLen) == NO_ERROR);
      assert(text == (char_t *) bytes + 2 && textLen == length && pos == length + 2);
      calls++;
      pos = 0; text = NULL;
      assert(mqttDeserializeString(bytes, length + 1, &pos, &text, &textLen) == ERROR_BUFFER_OVERFLOW);
      assert(pos == 0 && text == NULL); calls++;
   }
   for(unsigned k = 0; k < 2; k++)
   {
      MqttPacketType type = MQTT_PACKET_TYPE_CONNECT;
      MqttQosLevel qos = MQTT_QOS_LEVEL_0;
      bool_t dup = FALSE, retain = FALSE; size_t remaining = 17;
      pos = SIZE_MAX - k;
      assert(mqttDeserializeHeader(bytes, 0, &pos, &type, &dup, &qos,
         &retain, &remaining) == ERROR_INVALID_LENGTH);
      assert(pos == SIZE_MAX - k && remaining == 17); calls++;
      text = NULL; textLen = 91; pos = SIZE_MAX - k;
      assert(mqttDeserializeString(bytes, 0, &pos, &text, &textLen) == ERROR_BUFFER_OVERFLOW);
      assert(pos == SIZE_MAX - k && text == NULL && textLen == 91); calls++;
   }

   const uint16_t oldIds[] = {0, 1, 2, 65535};
   for(unsigned k = 0; k < 4; k++)
   for(unsigned id = 1; id <= 65535; id++)
   {
      MqttClientContext c; memset(&c, 0, sizeof(c)); c.packetId = oldIds[k];
      assert(mqttClientSetPacketId(&c, id) == NO_ERROR);
      assert(mqttClientFormatSubscribe(&c, "a", MQTT_QOS_LEVEL_0) == NO_ERROR);
      assert(c.packetLen == 8 && (unsigned)c.packet[2] * 256 + c.packet[3] == id);
      calls += 2;
   }
   MqttClientContext c; memset(&c, 0, sizeof(c));
   assert(mqttClientSetPacketId(NULL, 1) == ERROR_INVALID_PARAMETER);
   assert(mqttClientSetPacketId(&c, 0) == ERROR_INVALID_PARAMETER);
   MqttPublishInfo p; memset(&p, 0, sizeof(p));
   p.topicName = "A"; p.qos = MQTT_QOS_LEVEL_0;
   p.fragLen = 1; p.payload = bytes;
   for(unsigned k = 0; k < 3; k++)
   {
      p.payloadLen = SIZE_MAX - k;
      assert(mqttClientFormatPublish(&c, &p) == ERROR_INVALID_LENGTH); calls++;
   }
   p.payloadLen = 268435452;
   assert(mqttClientFormatPublish(&c, &p) == NO_ERROR); calls++;
   p.payloadLen++;
   assert(mqttClientFormatPublish(&c, &p) == ERROR_INVALID_LENGTH); calls++;
   printf("MQTT regression calls=%lu\n", calls);
   return 0;
}
