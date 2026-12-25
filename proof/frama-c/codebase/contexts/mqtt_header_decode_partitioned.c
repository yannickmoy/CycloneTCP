#include "mqtt/mqtt_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void){
 size_t pos=0;
 error_t error=mqttDeserializeHeader(NULL,0,&pos,NULL,NULL,NULL,NULL,NULL);
 /*@ assert empty: error==ERROR_INVALID_LENGTH && pos==0; */
 {
 uint8_t bytes[5];
 bytes[0]=0;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_0: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_0: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_0: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_0: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_0: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=1;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_1: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_1: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_1: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_1: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_1: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=2;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_2: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_2: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_2: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_2: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_2: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=3;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_3: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_3: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_3: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_3: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_3: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=4;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_4: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_4: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_4: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_4: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_4: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=5;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_5: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_5: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_5: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_5: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_5: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=6;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_6: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_6: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_6: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_6: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_6: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=7;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_7: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_7: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_7: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_7: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_7: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=8;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_8: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_8: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_8: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_8: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_8: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=9;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_9: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_9: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_9: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_9: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_9: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=10;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_10: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_10: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_10: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_10: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_10: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=11;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_11: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_11: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_11: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_11: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_11: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=12;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_12: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_12: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_12: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_12: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_12: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=13;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_13: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_13: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_13: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_13: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_13: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=14;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_14: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_14: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_14: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_14: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_14: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=15;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_15: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_15: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_15: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_15: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_15: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=16;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_16: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_16: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_16: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_16: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_16: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=17;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_17: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_17: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_17: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_17: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_17: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=18;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_18: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_18: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_18: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_18: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_18: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=19;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_19: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_19: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_19: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_19: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_19: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=20;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_20: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_20: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_20: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_20: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_20: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=21;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_21: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_21: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_21: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_21: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_21: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=22;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_22: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_22: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_22: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_22: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_22: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=23;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_23: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_23: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_23: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_23: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_23: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=24;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_24: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_24: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_24: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_24: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_24: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=25;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_25: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_25: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_25: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_25: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_25: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=26;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_26: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_26: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_26: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_26: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_26: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=27;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_27: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_27: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_27: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_27: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_27: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=28;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_28: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_28: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_28: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_28: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_28: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=29;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_29: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_29: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_29: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_29: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_29: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=30;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_30: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_30: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_30: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_30: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_30: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=31;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_31: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_31: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_31: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_31: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_31: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=32;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_32: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_32: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_32: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_32: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_32: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=33;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_33: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_33: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_33: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_33: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_33: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=34;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_34: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_34: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_34: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_34: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_34: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=35;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_35: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_35: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_35: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_35: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_35: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=36;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_36: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_36: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_36: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_36: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_36: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=37;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_37: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_37: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_37: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_37: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_37: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=38;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_38: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_38: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_38: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_38: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_38: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=39;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_39: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_39: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_39: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_39: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_39: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=40;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_40: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_40: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_40: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_40: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_40: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=41;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_41: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_41: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_41: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_41: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_41: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=42;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_42: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_42: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_42: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_42: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_42: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=43;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_43: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_43: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_43: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_43: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_43: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=44;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_44: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_44: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_44: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_44: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_44: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=45;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_45: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_45: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_45: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_45: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_45: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=46;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_46: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_46: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_46: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_46: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_46: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=47;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_47: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_47: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_47: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_47: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_47: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=48;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_48: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_48: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_48: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_48: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_48: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=49;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_49: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_49: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_49: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_49: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_49: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=50;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_50: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_50: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_50: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_50: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_50: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=51;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_51: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_51: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_51: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_51: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_51: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=52;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_52: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_52: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_52: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_52: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_52: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=53;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_53: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_53: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_53: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_53: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_53: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=54;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_54: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_54: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_54: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_54: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_54: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=55;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_55: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_55: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_55: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_55: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_55: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=56;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_56: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_56: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_56: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_56: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_56: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=57;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_57: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_57: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_57: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_57: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_57: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=58;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_58: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_58: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_58: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_58: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_58: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=59;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_59: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_59: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_59: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_59: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_59: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=60;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_60: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_60: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_60: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_60: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_60: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=61;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_61: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_61: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_61: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_61: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_61: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=62;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_62: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_62: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_62: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_62: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_62: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=63;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_63: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_63: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_63: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_63: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_63: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=64;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_64: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_64: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_64: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_64: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_64: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=65;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_65: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_65: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_65: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_65: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_65: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=66;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_66: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_66: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_66: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_66: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_66: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=67;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_67: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_67: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_67: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_67: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_67: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=68;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_68: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_68: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_68: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_68: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_68: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=69;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_69: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_69: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_69: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_69: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_69: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=70;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_70: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_70: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_70: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_70: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_70: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=71;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_71: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_71: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_71: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_71: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_71: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=72;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_72: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_72: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_72: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_72: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_72: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=73;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_73: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_73: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_73: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_73: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_73: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=74;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_74: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_74: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_74: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_74: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_74: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=75;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_75: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_75: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_75: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_75: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_75: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=76;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_76: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_76: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_76: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_76: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_76: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=77;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_77: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_77: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_77: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_77: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_77: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=78;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_78: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_78: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_78: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_78: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_78: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=79;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_79: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_79: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_79: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_79: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_79: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=80;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_80: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_80: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_80: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_80: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_80: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=81;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_81: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_81: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_81: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_81: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_81: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=82;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_82: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_82: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_82: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_82: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_82: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=83;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_83: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_83: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_83: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_83: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_83: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=84;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_84: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_84: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_84: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_84: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_84: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=85;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_85: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_85: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_85: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_85: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_85: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=86;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_86: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_86: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_86: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_86: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_86: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=87;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_87: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_87: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_87: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_87: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_87: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=88;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_88: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_88: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_88: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_88: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_88: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=89;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_89: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_89: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_89: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_89: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_89: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=90;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_90: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_90: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_90: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_90: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_90: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=91;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_91: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_91: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_91: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_91: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_91: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=92;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_92: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_92: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_92: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_92: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_92: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=93;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_93: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_93: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_93: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_93: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_93: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=94;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_94: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_94: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_94: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_94: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_94: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=95;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_95: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_95: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_95: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_95: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_95: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=96;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_96: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_96: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_96: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_96: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_96: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=97;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_97: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_97: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_97: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_97: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_97: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=98;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_98: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_98: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_98: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_98: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_98: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=99;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_99: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_99: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_99: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_99: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_99: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=100;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_100: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_100: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_100: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_100: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_100: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=101;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_101: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_101: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_101: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_101: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_101: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=102;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_102: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_102: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_102: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_102: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_102: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=103;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_103: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_103: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_103: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_103: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_103: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=104;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_104: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_104: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_104: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_104: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_104: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=105;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_105: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_105: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_105: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_105: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_105: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=106;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_106: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_106: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_106: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_106: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_106: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=107;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_107: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_107: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_107: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_107: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_107: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=108;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_108: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_108: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_108: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_108: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_108: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=109;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_109: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_109: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_109: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_109: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_109: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=110;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_110: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_110: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_110: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_110: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_110: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=111;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_111: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_111: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_111: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_111: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_111: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=112;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_112: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_112: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_112: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_112: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_112: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=113;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_113: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_113: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_113: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_113: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_113: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=114;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_114: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_114: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_114: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_114: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_114: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=115;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_115: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_115: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_115: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_115: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_115: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=116;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_116: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_116: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_116: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_116: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_116: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=117;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_117: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_117: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_117: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_117: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_117: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=118;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_118: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_118: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_118: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_118: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_118: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=119;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_119: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_119: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_119: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_119: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_119: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=120;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_120: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_120: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_120: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_120: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_120: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=121;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_121: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_121: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_121: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_121: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_121: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=122;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_122: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_122: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_122: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_122: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_122: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=123;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_123: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_123: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_123: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_123: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_123: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=124;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_124: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_124: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_124: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_124: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_124: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=125;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_125: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_125: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_125: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_125: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_125: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=126;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_126: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_126: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_126: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_126: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_126: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=127;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_127: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_127: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_127: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_127: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_127: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=128;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_128: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_128: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_128: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_128: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_128: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=129;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_129: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_129: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_129: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_129: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_129: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=130;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_130: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_130: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_130: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_130: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_130: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=131;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_131: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_131: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_131: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_131: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_131: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=132;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_132: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_132: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_132: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_132: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_132: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=133;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_133: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_133: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_133: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_133: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_133: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=134;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_134: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_134: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_134: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_134: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_134: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=135;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_135: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_135: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_135: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_135: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_135: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=136;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_136: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_136: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_136: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_136: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_136: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=137;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_137: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_137: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_137: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_137: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_137: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=138;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_138: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_138: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_138: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_138: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_138: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=139;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_139: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_139: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_139: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_139: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_139: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=140;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_140: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_140: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_140: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_140: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_140: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=141;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_141: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_141: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_141: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_141: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_141: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=142;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_142: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_142: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_142: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_142: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_142: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=143;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_143: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_143: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_143: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_143: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_143: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=144;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_144: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_144: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_144: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_144: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_144: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=145;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_145: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_145: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_145: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_145: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_145: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=146;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_146: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_146: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_146: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_146: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_146: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=147;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_147: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_147: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_147: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_147: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_147: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=148;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_148: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_148: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_148: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_148: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_148: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=149;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_149: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_149: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_149: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_149: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_149: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=150;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_150: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_150: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_150: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_150: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_150: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=151;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_151: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_151: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_151: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_151: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_151: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=152;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_152: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_152: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_152: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_152: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_152: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=153;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_153: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_153: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_153: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_153: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_153: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=154;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_154: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_154: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_154: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_154: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_154: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=155;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_155: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_155: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_155: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_155: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_155: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=156;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_156: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_156: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_156: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_156: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_156: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=157;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_157: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_157: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_157: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_157: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_157: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=158;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_158: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_158: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_158: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_158: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_158: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=159;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_159: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_159: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_159: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_159: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_159: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=160;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_160: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_160: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_160: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_160: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_160: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=161;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_161: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_161: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_161: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_161: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_161: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=162;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_162: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_162: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_162: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_162: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_162: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=163;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_163: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_163: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_163: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_163: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_163: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=164;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_164: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_164: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_164: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_164: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_164: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=165;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_165: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_165: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_165: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_165: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_165: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=166;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_166: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_166: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_166: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_166: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_166: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=167;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_167: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_167: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_167: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_167: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_167: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=168;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_168: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_168: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_168: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_168: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_168: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=169;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_169: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_169: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_169: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_169: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_169: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=170;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_170: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_170: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_170: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_170: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_170: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=171;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_171: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_171: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_171: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_171: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_171: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=172;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_172: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_172: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_172: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_172: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_172: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=173;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_173: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_173: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_173: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_173: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_173: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=174;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_174: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_174: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_174: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_174: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_174: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=175;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_175: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_175: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_175: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_175: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_175: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=176;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_176: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_176: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_176: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_176: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_176: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=177;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_177: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_177: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_177: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_177: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_177: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=178;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_178: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_178: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_178: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_178: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_178: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=179;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_179: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_179: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_179: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_179: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_179: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=180;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_180: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_180: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_180: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_180: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_180: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=181;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_181: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_181: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_181: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_181: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_181: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=182;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_182: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_182: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_182: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_182: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_182: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=183;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_183: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_183: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_183: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_183: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_183: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=184;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_184: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_184: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_184: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_184: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_184: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=185;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_185: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_185: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_185: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_185: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_185: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=186;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_186: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_186: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_186: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_186: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_186: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=187;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_187: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_187: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_187: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_187: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_187: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=188;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_188: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_188: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_188: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_188: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_188: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=189;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_189: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_189: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_189: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_189: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_189: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=190;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_190: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_190: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_190: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_190: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_190: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=191;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_191: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_191: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_191: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_191: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_191: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=192;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_192: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_192: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_192: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_192: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_192: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=193;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_193: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_193: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_193: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_193: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_193: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=194;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_194: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_194: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_194: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_194: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_194: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=195;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_195: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_195: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_195: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_195: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_195: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=196;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_196: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_196: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_196: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_196: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_196: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=197;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_197: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_197: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_197: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_197: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_197: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=198;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_198: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_198: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_198: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_198: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_198: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=199;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_199: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_199: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_199: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_199: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_199: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=200;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_200: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_200: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_200: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_200: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_200: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=201;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_201: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_201: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_201: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_201: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_201: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=202;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_202: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_202: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_202: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_202: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_202: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=203;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_203: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_203: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_203: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_203: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_203: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=204;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_204: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_204: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_204: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_204: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_204: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=205;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_205: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_205: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_205: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_205: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_205: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=206;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_206: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_206: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_206: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_206: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_206: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=207;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_207: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_207: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_207: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_207: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_207: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=208;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_208: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_208: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_208: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_208: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_208: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=209;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_209: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_209: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_209: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_209: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_209: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=210;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_210: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_210: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_210: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_210: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_210: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=211;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_211: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_211: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_211: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_211: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_211: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=212;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_212: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_212: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_212: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_212: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_212: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=213;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_213: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_213: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_213: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_213: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_213: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=214;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_214: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_214: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_214: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_214: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_214: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=215;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_215: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_215: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_215: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_215: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_215: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=216;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_216: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_216: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_216: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_216: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_216: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=217;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_217: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_217: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_217: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_217: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_217: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=218;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_218: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_218: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_218: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_218: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_218: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=219;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_219: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_219: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_219: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_219: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_219: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=220;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_220: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_220: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_220: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_220: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_220: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=221;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_221: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_221: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_221: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_221: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_221: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=222;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_222: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_222: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_222: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_222: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_222: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=223;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_223: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_223: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_223: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_223: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_223: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=224;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_224: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_224: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_224: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_224: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_224: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=225;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_225: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_225: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_225: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_225: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_225: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=226;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_226: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_226: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_226: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_226: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_226: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=227;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_227: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_227: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_227: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_227: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_227: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=228;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_228: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_228: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_228: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_228: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_228: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=229;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_229: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_229: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_229: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_229: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_229: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=230;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_230: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_230: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_230: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_230: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_230: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=231;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_231: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_231: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_231: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_231: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_231: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=232;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_232: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_232: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_232: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_232: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_232: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=233;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_233: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_233: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_233: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_233: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_233: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=234;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_234: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_234: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_234: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_234: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_234: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=235;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_235: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_235: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_235: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_235: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_235: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=236;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_236: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_236: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_236: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_236: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_236: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=237;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_237: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_237: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_237: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_237: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_237: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=238;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_238: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_238: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_238: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_238: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_238: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=239;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_239: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_239: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_239: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_239: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_239: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=240;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_240: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_240: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_240: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_240: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_240: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=241;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_241: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_241: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_241: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_241: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_241: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=242;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_242: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_242: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_242: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_242: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_242: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=243;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_243: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_243: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_243: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_243: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_243: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=244;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_244: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_244: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_244: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_244: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_244: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=245;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_245: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_245: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_245: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_245: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_245: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=246;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_246: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_246: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_246: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_246: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_246: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=247;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_247: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_247: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_247: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_247: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_247: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=248;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_248: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_248: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_248: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_248: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_248: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=249;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_249: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_249: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_249: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_249: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_249: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=250;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_250: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_250: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_250: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_250: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_250: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=251;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_251: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_251: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_251: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_251: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_251: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=252;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_252: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_252: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_252: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_252: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_252: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=253;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_253: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_253: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_253: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_253: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_253: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=254;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_254: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_254: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_254: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_254: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_254: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[5];
 bytes[0]=255;bytes[1]=Frama_C_interval(0,255);bytes[2]=Frama_C_interval(0,255);bytes[3]=Frama_C_interval(0,255);bytes[4]=Frama_C_interval(0,255);
 size_t length=Frama_C_unsigned_long_long_interval(0,SIZE_MAX),remaining;
 MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;pos=0;
 error=mqttDeserializeHeader(bytes,length,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert zero_frame_255: length==0 ==> error==ERROR_INVALID_LENGTH && pos==0 && !\initialized(&type) && !\initialized(&remaining); */
 /*@ assert outputs_255: length>=1 ==> \initialized(&type) && \initialized(&dup) && \initialized(&qos) && \initialized(&retain) && \initialized(&remaining); */
 /*@ assert flags_255: length>=1 ==> type==(bytes[0]>>4) && dup==((bytes[0]>>3)&1) && qos==((bytes[0]>>1)&3) && retain==(bytes[0]&1); */
 /*@ assert success_bounds_255: error==NO_ERROR ==> 2<=pos<=5 && pos<=length && remaining<=268435455; */
 /*@ assert failure_position_255: error!=NO_ERROR ==> pos==0; */
 }
 {
 uint8_t bytes[2]={0x3D,0};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_0: error==NO_ERROR && pos==2 && remaining==0 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,1};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_1: error==NO_ERROR && pos==2 && remaining==1 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,2};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_2: error==NO_ERROR && pos==2 && remaining==2 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,3};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_3: error==NO_ERROR && pos==2 && remaining==3 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,4};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_4: error==NO_ERROR && pos==2 && remaining==4 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,5};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_5: error==NO_ERROR && pos==2 && remaining==5 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,6};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_6: error==NO_ERROR && pos==2 && remaining==6 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,7};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_7: error==NO_ERROR && pos==2 && remaining==7 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,8};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_8: error==NO_ERROR && pos==2 && remaining==8 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,9};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_9: error==NO_ERROR && pos==2 && remaining==9 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,10};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_10: error==NO_ERROR && pos==2 && remaining==10 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,11};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_11: error==NO_ERROR && pos==2 && remaining==11 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,12};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_12: error==NO_ERROR && pos==2 && remaining==12 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,13};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_13: error==NO_ERROR && pos==2 && remaining==13 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,14};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_14: error==NO_ERROR && pos==2 && remaining==14 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,15};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_15: error==NO_ERROR && pos==2 && remaining==15 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,16};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_16: error==NO_ERROR && pos==2 && remaining==16 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,17};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_17: error==NO_ERROR && pos==2 && remaining==17 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,18};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_18: error==NO_ERROR && pos==2 && remaining==18 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,19};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_19: error==NO_ERROR && pos==2 && remaining==19 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,20};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_20: error==NO_ERROR && pos==2 && remaining==20 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,21};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_21: error==NO_ERROR && pos==2 && remaining==21 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,22};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_22: error==NO_ERROR && pos==2 && remaining==22 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,23};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_23: error==NO_ERROR && pos==2 && remaining==23 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,24};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_24: error==NO_ERROR && pos==2 && remaining==24 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,25};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_25: error==NO_ERROR && pos==2 && remaining==25 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,26};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_26: error==NO_ERROR && pos==2 && remaining==26 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,27};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_27: error==NO_ERROR && pos==2 && remaining==27 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,28};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_28: error==NO_ERROR && pos==2 && remaining==28 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,29};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_29: error==NO_ERROR && pos==2 && remaining==29 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,30};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_30: error==NO_ERROR && pos==2 && remaining==30 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,31};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_31: error==NO_ERROR && pos==2 && remaining==31 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,32};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_32: error==NO_ERROR && pos==2 && remaining==32 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,33};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_33: error==NO_ERROR && pos==2 && remaining==33 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,34};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_34: error==NO_ERROR && pos==2 && remaining==34 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,35};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_35: error==NO_ERROR && pos==2 && remaining==35 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,36};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_36: error==NO_ERROR && pos==2 && remaining==36 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,37};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_37: error==NO_ERROR && pos==2 && remaining==37 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,38};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_38: error==NO_ERROR && pos==2 && remaining==38 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,39};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_39: error==NO_ERROR && pos==2 && remaining==39 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,40};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_40: error==NO_ERROR && pos==2 && remaining==40 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,41};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_41: error==NO_ERROR && pos==2 && remaining==41 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,42};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_42: error==NO_ERROR && pos==2 && remaining==42 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,43};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_43: error==NO_ERROR && pos==2 && remaining==43 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,44};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_44: error==NO_ERROR && pos==2 && remaining==44 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,45};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_45: error==NO_ERROR && pos==2 && remaining==45 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,46};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_46: error==NO_ERROR && pos==2 && remaining==46 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,47};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_47: error==NO_ERROR && pos==2 && remaining==47 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,48};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_48: error==NO_ERROR && pos==2 && remaining==48 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,49};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_49: error==NO_ERROR && pos==2 && remaining==49 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,50};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_50: error==NO_ERROR && pos==2 && remaining==50 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,51};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_51: error==NO_ERROR && pos==2 && remaining==51 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,52};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_52: error==NO_ERROR && pos==2 && remaining==52 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,53};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_53: error==NO_ERROR && pos==2 && remaining==53 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,54};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_54: error==NO_ERROR && pos==2 && remaining==54 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,55};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_55: error==NO_ERROR && pos==2 && remaining==55 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,56};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_56: error==NO_ERROR && pos==2 && remaining==56 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,57};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_57: error==NO_ERROR && pos==2 && remaining==57 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,58};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_58: error==NO_ERROR && pos==2 && remaining==58 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,59};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_59: error==NO_ERROR && pos==2 && remaining==59 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,60};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_60: error==NO_ERROR && pos==2 && remaining==60 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,61};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_61: error==NO_ERROR && pos==2 && remaining==61 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,62};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_62: error==NO_ERROR && pos==2 && remaining==62 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,63};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_63: error==NO_ERROR && pos==2 && remaining==63 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,64};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_64: error==NO_ERROR && pos==2 && remaining==64 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,65};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_65: error==NO_ERROR && pos==2 && remaining==65 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,66};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_66: error==NO_ERROR && pos==2 && remaining==66 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,67};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_67: error==NO_ERROR && pos==2 && remaining==67 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,68};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_68: error==NO_ERROR && pos==2 && remaining==68 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,69};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_69: error==NO_ERROR && pos==2 && remaining==69 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,70};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_70: error==NO_ERROR && pos==2 && remaining==70 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,71};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_71: error==NO_ERROR && pos==2 && remaining==71 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,72};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_72: error==NO_ERROR && pos==2 && remaining==72 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,73};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_73: error==NO_ERROR && pos==2 && remaining==73 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,74};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_74: error==NO_ERROR && pos==2 && remaining==74 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,75};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_75: error==NO_ERROR && pos==2 && remaining==75 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,76};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_76: error==NO_ERROR && pos==2 && remaining==76 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,77};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_77: error==NO_ERROR && pos==2 && remaining==77 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,78};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_78: error==NO_ERROR && pos==2 && remaining==78 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,79};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_79: error==NO_ERROR && pos==2 && remaining==79 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,80};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_80: error==NO_ERROR && pos==2 && remaining==80 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,81};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_81: error==NO_ERROR && pos==2 && remaining==81 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,82};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_82: error==NO_ERROR && pos==2 && remaining==82 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,83};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_83: error==NO_ERROR && pos==2 && remaining==83 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,84};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_84: error==NO_ERROR && pos==2 && remaining==84 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,85};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_85: error==NO_ERROR && pos==2 && remaining==85 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,86};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_86: error==NO_ERROR && pos==2 && remaining==86 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,87};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_87: error==NO_ERROR && pos==2 && remaining==87 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,88};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_88: error==NO_ERROR && pos==2 && remaining==88 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,89};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_89: error==NO_ERROR && pos==2 && remaining==89 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,90};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_90: error==NO_ERROR && pos==2 && remaining==90 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,91};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_91: error==NO_ERROR && pos==2 && remaining==91 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,92};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_92: error==NO_ERROR && pos==2 && remaining==92 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,93};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_93: error==NO_ERROR && pos==2 && remaining==93 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,94};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_94: error==NO_ERROR && pos==2 && remaining==94 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,95};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_95: error==NO_ERROR && pos==2 && remaining==95 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,96};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_96: error==NO_ERROR && pos==2 && remaining==96 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,97};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_97: error==NO_ERROR && pos==2 && remaining==97 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,98};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_98: error==NO_ERROR && pos==2 && remaining==98 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,99};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_99: error==NO_ERROR && pos==2 && remaining==99 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,100};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_100: error==NO_ERROR && pos==2 && remaining==100 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,101};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_101: error==NO_ERROR && pos==2 && remaining==101 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,102};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_102: error==NO_ERROR && pos==2 && remaining==102 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,103};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_103: error==NO_ERROR && pos==2 && remaining==103 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,104};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_104: error==NO_ERROR && pos==2 && remaining==104 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,105};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_105: error==NO_ERROR && pos==2 && remaining==105 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,106};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_106: error==NO_ERROR && pos==2 && remaining==106 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,107};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_107: error==NO_ERROR && pos==2 && remaining==107 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,108};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_108: error==NO_ERROR && pos==2 && remaining==108 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,109};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_109: error==NO_ERROR && pos==2 && remaining==109 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,110};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_110: error==NO_ERROR && pos==2 && remaining==110 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,111};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_111: error==NO_ERROR && pos==2 && remaining==111 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,112};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_112: error==NO_ERROR && pos==2 && remaining==112 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,113};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_113: error==NO_ERROR && pos==2 && remaining==113 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,114};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_114: error==NO_ERROR && pos==2 && remaining==114 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,115};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_115: error==NO_ERROR && pos==2 && remaining==115 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,116};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_116: error==NO_ERROR && pos==2 && remaining==116 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,117};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_117: error==NO_ERROR && pos==2 && remaining==117 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,118};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_118: error==NO_ERROR && pos==2 && remaining==118 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,119};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_119: error==NO_ERROR && pos==2 && remaining==119 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,120};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_120: error==NO_ERROR && pos==2 && remaining==120 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,121};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_121: error==NO_ERROR && pos==2 && remaining==121 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,122};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_122: error==NO_ERROR && pos==2 && remaining==122 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,123};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_123: error==NO_ERROR && pos==2 && remaining==123 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,124};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_124: error==NO_ERROR && pos==2 && remaining==124 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,125};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_125: error==NO_ERROR && pos==2 && remaining==125 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,126};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_126: error==NO_ERROR && pos==2 && remaining==126 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,127};size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert minimal_prefix_127: error==NO_ERROR && pos==2 && remaining==127 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,0x81};const size_t pos=0;size_t remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,2,(size_t *)&pos,&type,&dup,&qos,&retain,&remaining);
 /*@ assert readonly_truncated: error==ERROR_INVALID_LENGTH && pos==0 && remaining==1 && type==3 && dup==1 && qos==2 && retain==1; */
 }
 {
 uint8_t bytes[2]={0x3D,0x81};size_t shared=0;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 error=mqttDeserializeHeader(bytes,2,&shared,&type,&dup,&qos,&retain,&shared);
 /*@ assert aliased_error_changes_cursor: error==ERROR_INVALID_LENGTH && shared==1; */
 }
 {
 const size_t pos=SIZE_MAX-1;error=mqttDeserializeHeader(NULL,0,(size_t *)&pos,NULL,NULL,NULL,NULL,NULL);
 /*@ assert high_readonly_error: error==ERROR_INVALID_LENGTH && pos==SIZE_MAX-1; */
 }
}
