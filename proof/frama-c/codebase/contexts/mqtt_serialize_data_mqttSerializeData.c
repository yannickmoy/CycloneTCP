#include "mqtt/mqtt_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint8_t)==1,"Reviewed uint64 size and octets");
void proofEvaGeneratedEntry(void) {
 error_t error;const size_t readonly=SIZE_MAX;
 error=mqttSerializeData(NULL,0,(size_t *)&readonly,NULL,0);
 /*@ assert readonly_error: error==ERROR_BUFFER_OVERFLOW && readonly==SIZE_MAX; */
 size_t pos=Frama_C_unsigned_long_long_interval(1,SIZE_MAX),old=pos;
 error=mqttSerializeData(NULL,0,&pos,NULL,0);
 /*@ assert full_position_error: error==ERROR_BUFFER_OVERFLOW && pos==old; */
 size_t length=Frama_C_unsigned_long_long_interval(1,SIZE_MAX);pos=0;
 error=mqttSerializeData(NULL,0,&pos,NULL,length);
 /*@ assert full_length_error: error==ERROR_BUFFER_OVERFLOW && pos==0; */
 uint8_t buffer[8],data[8];
 data[0]=Frama_C_interval(0,255);
 data[1]=Frama_C_interval(0,255);
 data[2]=Frama_C_interval(0,255);
 data[3]=Frama_C_interval(0,255);
 data[4]=Frama_C_interval(0,255);
 data[5]=Frama_C_interval(0,255);
 data[6]=Frama_C_interval(0,255);
 data[7]=Frama_C_interval(0,255);
 pos=0;error=mqttSerializeData(buffer,8,&pos,data,4);
 /*@ assert copy_status: error==NO_ERROR && pos==4; */
 /*@ assert copy_value: \forall integer j; 0<=j<4 ==> buffer[j]==data[j]; */
 /*@ assert copy_initialized: \initialized(buffer+(0 .. 3)); */
 /*@ assert tail_unwritten: !\initialized(&buffer[4]); */
 error=mqttSerializeData(buffer,8,&pos,buffer,4);
 /*@ assert same_object_disjoint: error==NO_ERROR && pos==8; */
 /*@ assert append_value: \forall integer j; 0<=j<4 ==> buffer[4+j]==data[j] && buffer[j]==data[j]; */
 error=mqttSerializeData(buffer,8,&pos,data+8,0);
 /*@ assert one_past_empty: error==NO_ERROR && pos==8; */
 /*@ assert empty_frame: \forall integer j; 0<=j<4 ==> buffer[4+j]==data[j] && buffer[j]==data[j]; */
 size_t offset=Frama_C_interval(0,6);pos=offset;size_t capacity=Frama_C_unsigned_long_long_interval(8,SIZE_MAX);
 error=mqttSerializeData(buffer,capacity,&pos,data,2);
 /*@ assert full_capacity: error==NO_ERROR && pos==offset+2; */
 /*@ assert selected_copy: buffer[offset]==data[0] && buffer[offset+1]==data[1]; */
}
