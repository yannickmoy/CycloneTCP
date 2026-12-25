#include "http/http_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 char out[8],unused;
 error_t result=httpDecodePercentEncodedString(NULL,out,SIZE_MAX);
 /*@ assert null_input: result==ERROR_INVALID_PARAMETER; */
 /*@ assert invalid_output_unwritten: !\initialized(out+(0 .. 7)); */
 result=httpDecodePercentEncodedString(&unused+1,NULL,SIZE_MAX);
 /*@ assert null_output: result==ERROR_INVALID_PARAMETER; */
 const char firstOnly='x';
 result=httpDecodePercentEncodedString(&firstOnly,out+8,0);
 /*@ assert zero_capacity: result==ERROR_FAILURE; */
 /*@ assert zero_output_unwritten: !\initialized(out+(0 .. 7)); */
 result=httpDecodePercentEncodedString("",out,8);
 /*@ assert empty_success: result==NO_ERROR && out[0]==0; */
 /*@ assert empty_suffix_unwritten: !\initialized(&out[1]); */
 char one[2];one[0]=(char)Frama_C_interval(0,255);one[1]=0;
 result=httpDecodePercentEncodedString(one,out,1);
 /*@ assert one_status: result==NO_ERROR || result==ERROR_FAILURE; */
 /*@ assert one_output_initialized: \initialized(&out[0]); */
 result=httpDecodePercentEncodedString("+",out,8);
 /*@ assert plus_space: result==NO_ERROR && out[0]==' ' && out[1]==0; */
 char inplace[8]={'a','+','b',0};
 result=httpDecodePercentEncodedString(inplace,inplace,8);
 /*@ assert inplace_status: result==NO_ERROR; */
 /*@ assert inplace_value: inplace[0]=='a' && inplace[1]==' ' && inplace[2]=='b' && inplace[3]==0; */
 char backward[8]={'x','a','+',0};
 result=httpDecodePercentEncodedString(backward+1,backward,8);
 /*@ assert backward_status: result==NO_ERROR; */
 /*@ assert backward_value: backward[0]=='a' && backward[1]==' ' && backward[2]==0; */
 result=httpDecodePercentEncodedString("%41",out,8);
 /*@ assert percent_status: result==NO_ERROR; */
 /*@ assert percent_terminated: out[1]==0; */
 /*@ assert percent_initialized: \initialized(out+(0 .. 1)); */
}
