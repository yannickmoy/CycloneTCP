#include "mqtt/mqtt_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(size_t)==8,"Reviewed size_t profile");
void proofEvaGeneratedEntry(void) {
 {
 uint8_t buffer[8];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);
 size_t pos=0,length;
 char_t *string;
 unsigned expected=(buffer[0]<<8)|buffer[1];
 error_t error=mqttDeserializeString(buffer,0,&pos,&string,&length);
 /*@ assert status_0_0: error==(0+2+expected<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_0: pos==(0+2+expected<=0 ? 0+2+expected : 0); */
 /*@ assert length_unwritten_0_0: !\initialized(&length); */
 /*@ assert pointer_0_0: 0+2+expected<=0 ==> string==(char_t *)(buffer+0+2); */
 /*@ assert pointer_initialized_0_0: 0+2+expected<=0 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_0_0: !(0+2+expected<=0) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);
 size_t pos=0,length;
 char_t *string;
 unsigned expected=(buffer[0]<<8)|buffer[1];
 error_t error=mqttDeserializeString(buffer,1,&pos,&string,&length);
 /*@ assert status_0_1: error==(0+2+expected<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_1: pos==(0+2+expected<=1 ? 0+2+expected : 0); */
 /*@ assert length_unwritten_0_1: !\initialized(&length); */
 /*@ assert pointer_0_1: 0+2+expected<=1 ==> string==(char_t *)(buffer+0+2); */
 /*@ assert pointer_initialized_0_1: 0+2+expected<=1 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_0_1: !(0+2+expected<=1) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);
 size_t pos=0,length;
 char_t *string;
 unsigned expected=(buffer[0]<<8)|buffer[1];
 error_t error=mqttDeserializeString(buffer,2,&pos,&string,&length);
 /*@ assert status_0_2: error==(0+2+expected<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_2: pos==(0+2+expected<=2 ? 0+2+expected : 0); */
 /*@ assert length_0_2: length==expected; */
 /*@ assert length_initialized_0_2: \initialized(&length); */
 /*@ assert pointer_0_2: 0+2+expected<=2 ==> string==(char_t *)(buffer+0+2); */
 /*@ assert pointer_initialized_0_2: 0+2+expected<=2 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_0_2: !(0+2+expected<=2) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);
 size_t pos=0,length;
 char_t *string;
 unsigned expected=(buffer[0]<<8)|buffer[1];
 error_t error=mqttDeserializeString(buffer,3,&pos,&string,&length);
 /*@ assert status_0_3: error==(0+2+expected<=3 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_3: pos==(0+2+expected<=3 ? 0+2+expected : 0); */
 /*@ assert length_0_3: length==expected; */
 /*@ assert length_initialized_0_3: \initialized(&length); */
 /*@ assert pointer_0_3: 0+2+expected<=3 ==> string==(char_t *)(buffer+0+2); */
 /*@ assert pointer_initialized_0_3: 0+2+expected<=3 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_0_3: !(0+2+expected<=3) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);
 size_t pos=0,length;
 char_t *string;
 unsigned expected=(buffer[0]<<8)|buffer[1];
 error_t error=mqttDeserializeString(buffer,4,&pos,&string,&length);
 /*@ assert status_0_4: error==(0+2+expected<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_4: pos==(0+2+expected<=4 ? 0+2+expected : 0); */
 /*@ assert length_0_4: length==expected; */
 /*@ assert length_initialized_0_4: \initialized(&length); */
 /*@ assert pointer_0_4: 0+2+expected<=4 ==> string==(char_t *)(buffer+0+2); */
 /*@ assert pointer_initialized_0_4: 0+2+expected<=4 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_0_4: !(0+2+expected<=4) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[0]=Frama_C_interval(0,255);buffer[1]=Frama_C_interval(0,255);
 size_t pos=0,length;
 char_t *string;
 unsigned expected=(buffer[0]<<8)|buffer[1];
 error_t error=mqttDeserializeString(buffer,8,&pos,&string,&length);
 /*@ assert status_0_8: error==(0+2+expected<=8 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_0_8: pos==(0+2+expected<=8 ? 0+2+expected : 0); */
 /*@ assert length_0_8: length==expected; */
 /*@ assert length_initialized_0_8: \initialized(&length); */
 /*@ assert pointer_0_8: 0+2+expected<=8 ==> string==(char_t *)(buffer+0+2); */
 /*@ assert pointer_initialized_0_8: 0+2+expected<=8 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_0_8: !(0+2+expected<=8) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);
 size_t pos=1,length;
 char_t *string;
 unsigned expected=(buffer[1]<<8)|buffer[2];
 error_t error=mqttDeserializeString(buffer,0,&pos,&string,&length);
 /*@ assert status_1_0: error==(1+2+expected<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_0: pos==(1+2+expected<=0 ? 1+2+expected : 1); */
 /*@ assert length_unwritten_1_0: !\initialized(&length); */
 /*@ assert pointer_1_0: 1+2+expected<=0 ==> string==(char_t *)(buffer+1+2); */
 /*@ assert pointer_initialized_1_0: 1+2+expected<=0 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_1_0: !(1+2+expected<=0) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);
 size_t pos=1,length;
 char_t *string;
 unsigned expected=(buffer[1]<<8)|buffer[2];
 error_t error=mqttDeserializeString(buffer,1,&pos,&string,&length);
 /*@ assert status_1_1: error==(1+2+expected<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_1: pos==(1+2+expected<=1 ? 1+2+expected : 1); */
 /*@ assert length_unwritten_1_1: !\initialized(&length); */
 /*@ assert pointer_1_1: 1+2+expected<=1 ==> string==(char_t *)(buffer+1+2); */
 /*@ assert pointer_initialized_1_1: 1+2+expected<=1 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_1_1: !(1+2+expected<=1) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);
 size_t pos=1,length;
 char_t *string;
 unsigned expected=(buffer[1]<<8)|buffer[2];
 error_t error=mqttDeserializeString(buffer,2,&pos,&string,&length);
 /*@ assert status_1_2: error==(1+2+expected<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_2: pos==(1+2+expected<=2 ? 1+2+expected : 1); */
 /*@ assert length_unwritten_1_2: !\initialized(&length); */
 /*@ assert pointer_1_2: 1+2+expected<=2 ==> string==(char_t *)(buffer+1+2); */
 /*@ assert pointer_initialized_1_2: 1+2+expected<=2 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_1_2: !(1+2+expected<=2) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);
 size_t pos=1,length;
 char_t *string;
 unsigned expected=(buffer[1]<<8)|buffer[2];
 error_t error=mqttDeserializeString(buffer,3,&pos,&string,&length);
 /*@ assert status_1_3: error==(1+2+expected<=3 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_3: pos==(1+2+expected<=3 ? 1+2+expected : 1); */
 /*@ assert length_1_3: length==expected; */
 /*@ assert length_initialized_1_3: \initialized(&length); */
 /*@ assert pointer_1_3: 1+2+expected<=3 ==> string==(char_t *)(buffer+1+2); */
 /*@ assert pointer_initialized_1_3: 1+2+expected<=3 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_1_3: !(1+2+expected<=3) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);
 size_t pos=1,length;
 char_t *string;
 unsigned expected=(buffer[1]<<8)|buffer[2];
 error_t error=mqttDeserializeString(buffer,4,&pos,&string,&length);
 /*@ assert status_1_4: error==(1+2+expected<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_4: pos==(1+2+expected<=4 ? 1+2+expected : 1); */
 /*@ assert length_1_4: length==expected; */
 /*@ assert length_initialized_1_4: \initialized(&length); */
 /*@ assert pointer_1_4: 1+2+expected<=4 ==> string==(char_t *)(buffer+1+2); */
 /*@ assert pointer_initialized_1_4: 1+2+expected<=4 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_1_4: !(1+2+expected<=4) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[1]=Frama_C_interval(0,255);buffer[2]=Frama_C_interval(0,255);
 size_t pos=1,length;
 char_t *string;
 unsigned expected=(buffer[1]<<8)|buffer[2];
 error_t error=mqttDeserializeString(buffer,8,&pos,&string,&length);
 /*@ assert status_1_8: error==(1+2+expected<=8 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_1_8: pos==(1+2+expected<=8 ? 1+2+expected : 1); */
 /*@ assert length_1_8: length==expected; */
 /*@ assert length_initialized_1_8: \initialized(&length); */
 /*@ assert pointer_1_8: 1+2+expected<=8 ==> string==(char_t *)(buffer+1+2); */
 /*@ assert pointer_initialized_1_8: 1+2+expected<=8 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_1_8: !(1+2+expected<=8) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 size_t pos=2,length;
 char_t *string;
 unsigned expected=(buffer[2]<<8)|buffer[3];
 error_t error=mqttDeserializeString(buffer,0,&pos,&string,&length);
 /*@ assert status_2_0: error==(2+2+expected<=0 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_0: pos==(2+2+expected<=0 ? 2+2+expected : 2); */
 /*@ assert length_unwritten_2_0: !\initialized(&length); */
 /*@ assert pointer_2_0: 2+2+expected<=0 ==> string==(char_t *)(buffer+2+2); */
 /*@ assert pointer_initialized_2_0: 2+2+expected<=0 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_2_0: !(2+2+expected<=0) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 size_t pos=2,length;
 char_t *string;
 unsigned expected=(buffer[2]<<8)|buffer[3];
 error_t error=mqttDeserializeString(buffer,1,&pos,&string,&length);
 /*@ assert status_2_1: error==(2+2+expected<=1 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_1: pos==(2+2+expected<=1 ? 2+2+expected : 2); */
 /*@ assert length_unwritten_2_1: !\initialized(&length); */
 /*@ assert pointer_2_1: 2+2+expected<=1 ==> string==(char_t *)(buffer+2+2); */
 /*@ assert pointer_initialized_2_1: 2+2+expected<=1 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_2_1: !(2+2+expected<=1) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 size_t pos=2,length;
 char_t *string;
 unsigned expected=(buffer[2]<<8)|buffer[3];
 error_t error=mqttDeserializeString(buffer,2,&pos,&string,&length);
 /*@ assert status_2_2: error==(2+2+expected<=2 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_2: pos==(2+2+expected<=2 ? 2+2+expected : 2); */
 /*@ assert length_unwritten_2_2: !\initialized(&length); */
 /*@ assert pointer_2_2: 2+2+expected<=2 ==> string==(char_t *)(buffer+2+2); */
 /*@ assert pointer_initialized_2_2: 2+2+expected<=2 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_2_2: !(2+2+expected<=2) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 size_t pos=2,length;
 char_t *string;
 unsigned expected=(buffer[2]<<8)|buffer[3];
 error_t error=mqttDeserializeString(buffer,3,&pos,&string,&length);
 /*@ assert status_2_3: error==(2+2+expected<=3 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_3: pos==(2+2+expected<=3 ? 2+2+expected : 2); */
 /*@ assert length_unwritten_2_3: !\initialized(&length); */
 /*@ assert pointer_2_3: 2+2+expected<=3 ==> string==(char_t *)(buffer+2+2); */
 /*@ assert pointer_initialized_2_3: 2+2+expected<=3 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_2_3: !(2+2+expected<=3) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 size_t pos=2,length;
 char_t *string;
 unsigned expected=(buffer[2]<<8)|buffer[3];
 error_t error=mqttDeserializeString(buffer,4,&pos,&string,&length);
 /*@ assert status_2_4: error==(2+2+expected<=4 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_4: pos==(2+2+expected<=4 ? 2+2+expected : 2); */
 /*@ assert length_2_4: length==expected; */
 /*@ assert length_initialized_2_4: \initialized(&length); */
 /*@ assert pointer_2_4: 2+2+expected<=4 ==> string==(char_t *)(buffer+2+2); */
 /*@ assert pointer_initialized_2_4: 2+2+expected<=4 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_2_4: !(2+2+expected<=4) ==> !\initialized(&string); */
 }
 {
 uint8_t buffer[8];
 buffer[2]=Frama_C_interval(0,255);buffer[3]=Frama_C_interval(0,255);
 size_t pos=2,length;
 char_t *string;
 unsigned expected=(buffer[2]<<8)|buffer[3];
 error_t error=mqttDeserializeString(buffer,8,&pos,&string,&length);
 /*@ assert status_2_8: error==(2+2+expected<=8 ? NO_ERROR : ERROR_BUFFER_OVERFLOW); */
 /*@ assert position_2_8: pos==(2+2+expected<=8 ? 2+2+expected : 2); */
 /*@ assert length_2_8: length==expected; */
 /*@ assert length_initialized_2_8: \initialized(&length); */
 /*@ assert pointer_2_8: 2+2+expected<=8 ==> string==(char_t *)(buffer+2+2); */
 /*@ assert pointer_initialized_2_8: 2+2+expected<=8 ==> \initialized(&string); */
 /*@ assert pointer_unwritten_2_8: !(2+2+expected<=8) ==> !\initialized(&string); */
 }
 size_t pos=SIZE_MAX-2;error_t error=mqttDeserializeString(NULL,0,&pos,NULL,NULL);
 /*@ assert maximum_nonwrapping_prefix: error==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX-2; */
 uint8_t tiny[2];pos=0;error=mqttDeserializeString(tiny+2,0,&pos,NULL,NULL);
 /*@ assert one_past_prefix_failure: error==ERROR_BUFFER_OVERFLOW && pos==0; */
 /*@ assert unused_input: !\initialized(&tiny[0]) && !\initialized(&tiny[1]); */
 tiny[0]=255;tiny[1]=255;size_t length;pos=0;error=mqttDeserializeString(tiny,2,&pos,NULL,&length);
 /*@ assert full_length_payload_failure: error==ERROR_BUFFER_OVERFLOW && pos==0 && length==65535; */
 tiny[0]=0;tiny[1]=0;char_t *string;pos=0;error=mqttDeserializeString(tiny,2,&pos,&string,&length);
 /*@ assert empty_string_one_past: error==NO_ERROR && pos==2 && length==0 && string==(char_t *)(tiny+2); */
}
