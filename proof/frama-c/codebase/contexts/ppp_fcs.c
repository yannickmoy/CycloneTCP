#include "ppp/ppp.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(size_t)==8 && sizeof(fcsTable)/sizeof(fcsTable[0])==256,"Reviewed FCS profile");
void proofEvaGeneratedEntry(void) {
 uint8_t data[4];
 data[0]=Frama_C_interval(0,255);uint8_t old0=data[0];
 data[1]=Frama_C_interval(0,255);uint8_t old1=data[1];
 data[2]=Frama_C_interval(0,255);uint8_t old2=data[2];
 data[3]=Frama_C_interval(0,255);uint8_t old3=data[3];
 uint16_t result;
 result=pppCalcFcs(data,0);
 /*@ assert fold_0: result==(uint16_t)~pppFcsFold(&data[0],0); */
 /*@ assert frame_0_0: data[0]==old0; */
 /*@ assert frame_0_1: data[1]==old1; */
 /*@ assert frame_0_2: data[2]==old2; */
 /*@ assert frame_0_3: data[3]==old3; */
 result=pppCalcFcs(data,1);
 /*@ assert fold_1: result==(uint16_t)~pppFcsFold(&data[0],1); */
 /*@ assert frame_1_0: data[0]==old0; */
 /*@ assert frame_1_1: data[1]==old1; */
 /*@ assert frame_1_2: data[2]==old2; */
 /*@ assert frame_1_3: data[3]==old3; */
 result=pppCalcFcs(data,2);
 /*@ assert fold_2: result==(uint16_t)~pppFcsFold(&data[0],2); */
 /*@ assert frame_2_0: data[0]==old0; */
 /*@ assert frame_2_1: data[1]==old1; */
 /*@ assert frame_2_2: data[2]==old2; */
 /*@ assert frame_2_3: data[3]==old3; */
 result=pppCalcFcs(data,3);
 /*@ assert fold_3: result==(uint16_t)~pppFcsFold(&data[0],3); */
 /*@ assert frame_3_0: data[0]==old0; */
 /*@ assert frame_3_1: data[1]==old1; */
 /*@ assert frame_3_2: data[2]==old2; */
 /*@ assert frame_3_3: data[3]==old3; */
 result=pppCalcFcs(data,4);
 /*@ assert fold_4: result==(uint16_t)~pppFcsFold(&data[0],4); */
 /*@ assert frame_4_0: data[0]==old0; */
 /*@ assert frame_4_1: data[1]==old1; */
 /*@ assert frame_4_2: data[2]==old2; */
 /*@ assert frame_4_3: data[3]==old3; */
 result=pppCalcFcs(NULL,0);
 /*@ assert empty_null: result==0; */
 result=pppCalcFcs(data+4,0);
 /*@ assert empty_onepast: result==0; */
 const uint8_t check[9]={49,50,51,52,53,54,55,56,57};
 result=pppCalcFcs(check,9);
 /*@ assert check_vector: result==0x906e; */
}
