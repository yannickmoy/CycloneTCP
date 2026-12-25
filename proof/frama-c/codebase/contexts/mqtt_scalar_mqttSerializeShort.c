#include "mqtt/mqtt_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(size_t)==8,"Reviewed size_t profile");
void proofEvaGeneratedEntry(void) {
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=0,old=pos;
 /*@ assert unwritten_entry_0_p0: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,0,&pos,value);
 /*@ assert status_0_p0: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p0: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert encoded_0_p0: old+2<=0 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_0_p0: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=1,old=pos;
 /*@ assert unwritten_entry_0_p1: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,0,&pos,value);
 /*@ assert status_0_p1: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p1: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert encoded_0_p1: old+2<=0 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_0_p1: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=2,old=pos;
 /*@ assert unwritten_entry_0_p2: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,0,&pos,value);
 /*@ assert status_0_p2: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p2: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert encoded_0_p2: old+2<=0 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_0_p2: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=3,old=pos;
 /*@ assert unwritten_entry_0_p3: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,0,&pos,value);
 /*@ assert status_0_p3: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p3: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert encoded_0_p3: old+2<=0 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_0_p3: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=4,old=pos;
 /*@ assert unwritten_entry_0_p4: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,0,&pos,value);
 /*@ assert status_0_p4: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p4: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert encoded_0_p4: old+2<=0 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_0_p4: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=5,old=pos;
 /*@ assert unwritten_entry_0_p5: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,0,&pos,value);
 /*@ assert status_0_p5: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p5: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert encoded_0_p5: old+2<=0 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_0_p5: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=0,old=pos;
 /*@ assert unwritten_entry_1_p0: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,1,&pos,value);
 /*@ assert status_1_p0: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p0: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert encoded_1_p0: old+2<=1 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_1_p0: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=1,old=pos;
 /*@ assert unwritten_entry_1_p1: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,1,&pos,value);
 /*@ assert status_1_p1: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p1: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert encoded_1_p1: old+2<=1 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_1_p1: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=2,old=pos;
 /*@ assert unwritten_entry_1_p2: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,1,&pos,value);
 /*@ assert status_1_p2: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p2: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert encoded_1_p2: old+2<=1 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_1_p2: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=3,old=pos;
 /*@ assert unwritten_entry_1_p3: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,1,&pos,value);
 /*@ assert status_1_p3: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p3: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert encoded_1_p3: old+2<=1 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_1_p3: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=4,old=pos;
 /*@ assert unwritten_entry_1_p4: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,1,&pos,value);
 /*@ assert status_1_p4: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p4: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert encoded_1_p4: old+2<=1 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_1_p4: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=5,old=pos;
 /*@ assert unwritten_entry_1_p5: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,1,&pos,value);
 /*@ assert status_1_p5: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p5: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert encoded_1_p5: old+2<=1 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_1_p5: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=0,old=pos;
 /*@ assert unwritten_entry_2_p0: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,2,&pos,value);
 /*@ assert status_2_p0: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p0: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert encoded_2_p0: old+2<=2 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_2_p0: !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=1,old=pos;
 /*@ assert unwritten_entry_2_p1: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,2,&pos,value);
 /*@ assert status_2_p1: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p1: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert encoded_2_p1: old+2<=2 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_2_p1: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=2,old=pos;
 /*@ assert unwritten_entry_2_p2: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,2,&pos,value);
 /*@ assert status_2_p2: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p2: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert encoded_2_p2: old+2<=2 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_2_p2: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=3,old=pos;
 /*@ assert unwritten_entry_2_p3: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,2,&pos,value);
 /*@ assert status_2_p3: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p3: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert encoded_2_p3: old+2<=2 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_2_p3: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=4,old=pos;
 /*@ assert unwritten_entry_2_p4: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,2,&pos,value);
 /*@ assert status_2_p4: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p4: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert encoded_2_p4: old+2<=2 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_2_p4: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=5,old=pos;
 /*@ assert unwritten_entry_2_p5: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,2,&pos,value);
 /*@ assert status_2_p5: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p5: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert encoded_2_p5: old+2<=2 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_2_p5: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=0,old=pos;
 /*@ assert unwritten_entry_4_p0: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,4,&pos,value);
 /*@ assert status_4_p0: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p0: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert encoded_4_p0: old+2<=4 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_4_p0: !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=1,old=pos;
 /*@ assert unwritten_entry_4_p1: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,4,&pos,value);
 /*@ assert status_4_p1: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p1: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert encoded_4_p1: old+2<=4 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_4_p1: !\initialized(&buffer[0]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=2,old=pos;
 /*@ assert unwritten_entry_4_p2: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,4,&pos,value);
 /*@ assert status_4_p2: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p2: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert encoded_4_p2: old+2<=4 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_4_p2: !\initialized(&buffer[0]) && !\initialized(&buffer[1]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=3,old=pos;
 /*@ assert unwritten_entry_4_p3: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,4,&pos,value);
 /*@ assert status_4_p3: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p3: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert encoded_4_p3: old+2<=4 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_4_p3: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=4,old=pos;
 /*@ assert unwritten_entry_4_p4: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,4,&pos,value);
 /*@ assert status_4_p4: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p4: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert encoded_4_p4: old+2<=4 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_4_p4: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }
 {
 uint8_t buffer[4];
 uint16_t value=Frama_C_interval(0,65535);
 size_t pos=5,old=pos;
 /*@ assert unwritten_entry_4_p5: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 error_t result=mqttSerializeShort(buffer,4,&pos,value);
 /*@ assert status_4_p5: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p5: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert encoded_4_p5: old+2<=4 ==> (buffer[old]==((value>>8)&255) && buffer[old+1]==(value&255)); */
 /*@ assert frame_4_p5: !\initialized(&buffer[0]) && !\initialized(&buffer[1]) && !\initialized(&buffer[2]) && !\initialized(&buffer[3]); */
 }

 size_t pos=SIZE_MAX-2;error_t result=mqttSerializeShort(NULL,0,&pos,0);
 /*@ assert upper_position_rejected: result==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX-2; */
 uint8_t unused[1];pos=0;result=mqttSerializeShort(unused+1,0,&pos,0);
 /*@ assert one_past_rejected: result==ERROR_BUFFER_OVERFLOW && pos==0 && !\initialized(&unused[0]); */
}
