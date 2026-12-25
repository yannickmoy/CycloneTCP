#include "netbios/nbns_common.c"
#include <__fc_builtin.h>
#include <limits.h>
#include <stdint.h>
_Static_assert(NBNS_CLIENT_SUPPORT==ENABLED && NBNS_RESPONDER_SUPPORT==ENABLED && IPV4_SUPPORT==ENABLED,"Reviewed active profile");
_Static_assert(_Alignof(NbnsHeader)==1 && sizeof(NbnsHeader)==12,"Packed header representation");
void proofEvaGeneratedEntry(void) {
 size_t result=nbnsParseName(NULL,0,0,NULL);
 /*@ assert empty: result==0; */
 char_t unused[16];result=nbnsParseName(NULL,0,SIZE_MAX,unused);
 /*@ assert wrapped_rejected: result==0; */
 /*@ assert untouched_empty: !\initialized(&unused[0]); */
 uint8_t message[64];
 message[0]=(uint8_t)Frama_C_interval(0,255);
 message[1]=(uint8_t)Frama_C_interval(0,255);
 message[2]=(uint8_t)Frama_C_interval(0,255);
 message[3]=(uint8_t)Frama_C_interval(0,255);
 message[4]=(uint8_t)Frama_C_interval(0,255);
 message[5]=(uint8_t)Frama_C_interval(0,255);
 message[6]=(uint8_t)Frama_C_interval(0,255);
 message[7]=(uint8_t)Frama_C_interval(0,255);
 message[8]=(uint8_t)Frama_C_interval(0,255);
 message[9]=(uint8_t)Frama_C_interval(0,255);
 message[10]=(uint8_t)Frama_C_interval(0,255);
 message[11]=(uint8_t)Frama_C_interval(0,255);
 message[12]=(uint8_t)Frama_C_interval(0,255);
 message[13]=(uint8_t)Frama_C_interval(0,255);
 message[14]=(uint8_t)Frama_C_interval(0,255);
 message[15]=(uint8_t)Frama_C_interval(0,255);
 message[16]=(uint8_t)Frama_C_interval(0,255);
 message[17]=(uint8_t)Frama_C_interval(0,255);
 message[18]=(uint8_t)Frama_C_interval(0,255);
 message[19]=(uint8_t)Frama_C_interval(0,255);
 message[20]=(uint8_t)Frama_C_interval(0,255);
 message[21]=(uint8_t)Frama_C_interval(0,255);
 message[22]=(uint8_t)Frama_C_interval(0,255);
 message[23]=(uint8_t)Frama_C_interval(0,255);
 message[24]=(uint8_t)Frama_C_interval(0,255);
 message[25]=(uint8_t)Frama_C_interval(0,255);
 message[26]=(uint8_t)Frama_C_interval(0,255);
 message[27]=(uint8_t)Frama_C_interval(0,255);
 message[28]=(uint8_t)Frama_C_interval(0,255);
 message[29]=(uint8_t)Frama_C_interval(0,255);
 message[30]=(uint8_t)Frama_C_interval(0,255);
 message[31]=(uint8_t)Frama_C_interval(0,255);
 message[32]=(uint8_t)Frama_C_interval(0,255);
 message[33]=(uint8_t)Frama_C_interval(0,255);
 message[34]=(uint8_t)Frama_C_interval(0,255);
 message[35]=(uint8_t)Frama_C_interval(0,255);
 message[36]=(uint8_t)Frama_C_interval(0,255);
 message[37]=(uint8_t)Frama_C_interval(0,255);
 message[38]=(uint8_t)Frama_C_interval(0,255);
 message[39]=(uint8_t)Frama_C_interval(0,255);
 message[40]=(uint8_t)Frama_C_interval(0,255);
 message[41]=(uint8_t)Frama_C_interval(0,255);
 message[42]=(uint8_t)Frama_C_interval(0,255);
 message[43]=(uint8_t)Frama_C_interval(0,255);
 message[44]=(uint8_t)Frama_C_interval(0,255);
 message[45]=(uint8_t)Frama_C_interval(0,255);
 message[46]=(uint8_t)Frama_C_interval(0,255);
 message[47]=(uint8_t)Frama_C_interval(0,255);
 message[48]=(uint8_t)Frama_C_interval(0,255);
 message[49]=(uint8_t)Frama_C_interval(0,255);
 message[50]=(uint8_t)Frama_C_interval(0,255);
 message[51]=(uint8_t)Frama_C_interval(0,255);
 message[52]=(uint8_t)Frama_C_interval(0,255);
 message[53]=(uint8_t)Frama_C_interval(0,255);
 message[54]=(uint8_t)Frama_C_interval(0,255);
 message[55]=(uint8_t)Frama_C_interval(0,255);
 message[56]=(uint8_t)Frama_C_interval(0,255);
 message[57]=(uint8_t)Frama_C_interval(0,255);
 message[58]=(uint8_t)Frama_C_interval(0,255);
 message[59]=(uint8_t)Frama_C_interval(0,255);
 message[60]=(uint8_t)Frama_C_interval(0,255);
 message[61]=(uint8_t)Frama_C_interval(0,255);
 message[62]=(uint8_t)Frama_C_interval(0,255);
 message[63]=(uint8_t)Frama_C_interval(0,255);
 char_t output[18];output[0]=17;output[17]=29;
 result=nbnsParseName((const NbnsHeader *)message,64,0,NULL);
 /*@ assert scan_0: result==0 || result==34; */
 result=nbnsParseName((const NbnsHeader *)message,64,0,output+1);
 /*@ assert decode_0: result==0 || result==34; */
 /*@ assert frame_0: output[0]==17 && output[17]==29; */
 /*@ assert initialized_0: result!=0 ==> (\exists integer k; 0<=k<=15 && \initialized((output+1)+(0..k)) && (output+1)[k]==0); */
 result=nbnsParseName((const NbnsHeader *)message,64,12,NULL);
 /*@ assert scan_12: result==0 || result==46; */
 result=nbnsParseName((const NbnsHeader *)message,64,12,output+1);
 /*@ assert decode_12: result==0 || result==46; */
 /*@ assert frame_12: output[0]==17 && output[17]==29; */
 /*@ assert initialized_12: result!=0 ==> (\exists integer k; 0<=k<=15 && \initialized((output+1)+(0..k)) && (output+1)[k]==0); */
 result=nbnsParseName((const NbnsHeader *)message,64,30,NULL);
 /*@ assert scan_30: result==0 || result==64; */
 result=nbnsParseName((const NbnsHeader *)message,64,30,output+1);
 /*@ assert decode_30: result==0 || result==64; */
 /*@ assert frame_30: output[0]==17 && output[17]==29; */
 /*@ assert initialized_30: result!=0 ==> (\exists integer k; 0<=k<=15 && \initialized((output+1)+(0..k)) && (output+1)[k]==0); */
 message[12]=32;
 message[13]='A';
 message[14]='A';
 message[15]='A';
 message[16]='A';
 message[17]='A';
 message[18]='A';
 message[19]='A';
 message[20]='A';
 message[21]='A';
 message[22]='A';
 message[23]='A';
 message[24]='A';
 message[25]='A';
 message[26]='A';
 message[27]='A';
 message[28]='A';
 message[29]='A';
 message[30]='A';
 message[31]='A';
 message[32]='A';
 message[33]='A';
 message[34]='A';
 message[35]='A';
 message[36]='A';
 message[37]='A';
 message[38]='A';
 message[39]='A';
 message[40]='A';
 message[41]='A';
 message[42]='A';
 message[43]='A';
 message[44]='A';
 message[45]=0;
 result=nbnsParseName((const NbnsHeader *)message,47,12,unused);
 /*@ assert exact_success: result==46; */
 /*@ assert success_initialization: \initialized(unused+(0..15)); */
 /*@ assert terminator: unused[15]==0; */
}
