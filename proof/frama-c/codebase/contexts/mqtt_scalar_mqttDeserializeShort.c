#include "mqtt/mqtt_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(size_t)==8,"Reviewed size_t profile");
void proofEvaGeneratedEntry(void) {
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=0,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_0_p0: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,0,&pos,&value);
 /*@ assert status_0_p0: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p0: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert decoded_0_p0: old+2<=0 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_0_p0: old+2>0 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=1,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_0_p1: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,0,&pos,&value);
 /*@ assert status_0_p1: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p1: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert decoded_0_p1: old+2<=0 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_0_p1: old+2>0 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=2,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_0_p2: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,0,&pos,&value);
 /*@ assert status_0_p2: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p2: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert decoded_0_p2: old+2<=0 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_0_p2: old+2>0 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=3,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_0_p3: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,0,&pos,&value);
 /*@ assert status_0_p3: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p3: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert decoded_0_p3: old+2<=0 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_0_p3: old+2>0 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=4,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_0_p4: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,0,&pos,&value);
 /*@ assert status_0_p4: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p4: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert decoded_0_p4: old+2<=0 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_0_p4: old+2>0 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=5,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_0_p5: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,0,&pos,&value);
 /*@ assert status_0_p5: result==(old+2<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_p5: pos==(old+2<=0 ? old+2 : old); */
 /*@ assert decoded_0_p5: old+2<=0 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_0_p5: old+2>0 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=0,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_1_p0: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,1,&pos,&value);
 /*@ assert status_1_p0: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p0: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert decoded_1_p0: old+2<=1 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_1_p0: old+2>1 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=1,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_1_p1: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,1,&pos,&value);
 /*@ assert status_1_p1: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p1: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert decoded_1_p1: old+2<=1 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_1_p1: old+2>1 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=2,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_1_p2: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,1,&pos,&value);
 /*@ assert status_1_p2: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p2: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert decoded_1_p2: old+2<=1 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_1_p2: old+2>1 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=3,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_1_p3: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,1,&pos,&value);
 /*@ assert status_1_p3: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p3: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert decoded_1_p3: old+2<=1 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_1_p3: old+2>1 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=4,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_1_p4: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,1,&pos,&value);
 /*@ assert status_1_p4: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p4: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert decoded_1_p4: old+2<=1 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_1_p4: old+2>1 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=5,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_1_p5: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,1,&pos,&value);
 /*@ assert status_1_p5: result==(old+2<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_p5: pos==(old+2<=1 ? old+2 : old); */
 /*@ assert decoded_1_p5: old+2<=1 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_1_p5: old+2>1 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=0,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_2_p0: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,2,&pos,&value);
 /*@ assert status_2_p0: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p0: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert decoded_2_p0: old+2<=2 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_2_p0: old+2>2 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=1,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_2_p1: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,2,&pos,&value);
 /*@ assert status_2_p1: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p1: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert decoded_2_p1: old+2<=2 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_2_p1: old+2>2 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=2,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_2_p2: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,2,&pos,&value);
 /*@ assert status_2_p2: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p2: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert decoded_2_p2: old+2<=2 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_2_p2: old+2>2 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=3,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_2_p3: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,2,&pos,&value);
 /*@ assert status_2_p3: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p3: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert decoded_2_p3: old+2<=2 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_2_p3: old+2>2 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=4,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_2_p4: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,2,&pos,&value);
 /*@ assert status_2_p4: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p4: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert decoded_2_p4: old+2<=2 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_2_p4: old+2>2 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=5,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_2_p5: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,2,&pos,&value);
 /*@ assert status_2_p5: result==(old+2<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_p5: pos==(old+2<=2 ? old+2 : old); */
 /*@ assert decoded_2_p5: old+2<=2 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_2_p5: old+2>2 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=0,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_4_p0: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,4,&pos,&value);
 /*@ assert status_4_p0: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p0: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert decoded_4_p0: old+2<=4 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_4_p0: old+2>4 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=1,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_4_p1: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,4,&pos,&value);
 /*@ assert status_4_p1: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p1: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert decoded_4_p1: old+2<=4 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_4_p1: old+2>4 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=2,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_4_p2: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,4,&pos,&value);
 /*@ assert status_4_p2: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p2: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert decoded_4_p2: old+2<=4 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_4_p2: old+2>4 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=3,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_4_p3: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,4,&pos,&value);
 /*@ assert status_4_p3: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p3: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert decoded_4_p3: old+2<=4 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_4_p3: old+2>4 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=4,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_4_p4: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,4,&pos,&value);
 /*@ assert status_4_p4: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p4: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert decoded_4_p4: old+2<=4 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_4_p4: old+2>4 ==> !\initialized(&value); */
 }
 {
 uint8_t buffer[4];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 uint16_t value;
 size_t pos=5,old=pos;
 uint8_t a=old<4 ? buffer[old] : 0,bv=old<3 ? buffer[old+1] : 0;
 /*@ assert unwritten_entry_4_p5: !\initialized(&value); */
 error_t result=mqttDeserializeShort(buffer,4,&pos,&value);
 /*@ assert status_4_p5: result==(old+2<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_4_p5: pos==(old+2<=4 ? old+2 : old); */
 /*@ assert decoded_4_p5: old+2<=4 ==> \initialized(&value) && value==((a<<8)|bv); */
 /*@ assert unwritten_4_p5: old+2>4 ==> !\initialized(&value); */
 }

 size_t pos=SIZE_MAX-2;error_t result=mqttDeserializeShort(NULL,0,&pos,NULL);
 /*@ assert upper_position_rejected: result==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX-2; */
 uint8_t unused[1];pos=0;result=mqttDeserializeShort(unused+1,0,&pos,NULL);
 /*@ assert one_past_rejected: result==ERROR_BUFFER_OVERFLOW && pos==0 && !\initialized(&unused[0]); */
}
