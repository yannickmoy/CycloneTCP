#include "mqtt/mqtt_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(size_t)==8 && sizeof(MqttPacketHeader)==1 && sizeof(MqttPacketType)==4 && sizeof(MqttQosLevel)==4,"Reviewed widths and packed header");
void proofEvaGeneratedEntry(void){
 size_t pos=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),oldpos=pos;
 size_t huge=Frama_C_unsigned_long_long_interval(268435456,SIZE_MAX);
 error_t error=mqttSerializeHeader(NULL,&pos,(MqttPacketType)UINT32_MAX,INT_MIN,(MqttQosLevel)UINT32_MAX,INT_MAX,huge);
 /*@ assert length_error: error==ERROR_INVALID_LENGTH && pos==oldpos; */
 const size_t readonly=0;
 error=mqttSerializeHeader(NULL,(size_t *)&readonly,MQTT_PACKET_TYPE_PUBLISH,0,MQTT_QOS_LEVEL_0,0,0);
 /*@ assert position_error: error==ERROR_BUFFER_OVERFLOW && readonly==0; */
 uint8_t bytes[8];pos=8;
 MqttPacketType type=(MqttPacketType)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 MqttQosLevel qos=(MqttQosLevel)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 bool_t dup=Frama_C_interval(INT_MIN,INT_MAX),retain=Frama_C_interval(INT_MIN,INT_MAX);
 size_t length=Frama_C_unsigned_long_long_interval(0,268435455);
 size_t k=length<128?1:length<16384?2:length<2097152?3:4;
 error=mqttSerializeHeader(bytes,&pos,type,dup,qos,retain,length);
 /*@ assert status: error==NO_ERROR && pos==7-k; */
 /*@ assert initialized: \initialized(bytes+(7-k..7)); */
 /*@ assert flags: bytes[7-k]==(((type&15)<<4)|((dup&1)<<3)|((qos&3)<<1)|(retain&1)); */
 /*@ assert length_bytes: \forall integer j;0<=j<k ==> bytes[8-k+j]==(((length>>(7*j))&127)|(j+1<k?128:0)); */
 /*@ assert prefix_unwritten: !\initialized(&bytes[0]); */
}
