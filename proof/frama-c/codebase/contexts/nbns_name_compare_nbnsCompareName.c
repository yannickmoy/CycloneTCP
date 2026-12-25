#include "netbios/nbns_common.c"
#include <__fc_builtin.h>
#include <limits.h>
#include <stdint.h>
_Static_assert(NBNS_CLIENT_SUPPORT==ENABLED && NBNS_RESPONDER_SUPPORT==ENABLED && IPV4_SUPPORT==ENABLED,"Reviewed active profile");
void proofEvaGeneratedEntry(void) {
 bool_t result=nbnsCompareName(NULL,0,0,NULL);
 /*@ assert empty: result==FALSE; */
 result=nbnsCompareName(NULL,0,SIZE_MAX,NULL);
 /*@ assert wrapped_rejected: result==FALSE; */
 uint8_t message[64];char_t name[15],unused[15];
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
 name[0]=(char_t)Frama_C_interval(-128,127);
 name[1]=(char_t)Frama_C_interval(-128,127);
 name[2]=(char_t)Frama_C_interval(-128,127);
 name[3]=(char_t)Frama_C_interval(-128,127);
 name[4]=(char_t)Frama_C_interval(-128,127);
 name[5]=(char_t)Frama_C_interval(-128,127);
 name[6]=(char_t)Frama_C_interval(-128,127);
 name[7]=(char_t)Frama_C_interval(-128,127);
 name[8]=(char_t)Frama_C_interval(-128,127);
 name[9]=(char_t)Frama_C_interval(-128,127);
 name[10]=(char_t)Frama_C_interval(-128,127);
 name[11]=(char_t)Frama_C_interval(-128,127);
 name[12]=(char_t)Frama_C_interval(-128,127);
 name[13]=(char_t)Frama_C_interval(-128,127);
 name[14]=(char_t)Frama_C_interval(-128,127);
 result=nbnsCompareName((const NbnsHeader *)message,64,0,name);
 /*@ assert boolean_0: result==FALSE || result==TRUE; */
 /*@ assert unused_0: !\initialized(&unused[0]); */
 result=nbnsCompareName((const NbnsHeader *)message,64,12,name);
 /*@ assert boolean_12: result==FALSE || result==TRUE; */
 /*@ assert unused_12: !\initialized(&unused[0]); */
 result=nbnsCompareName((const NbnsHeader *)message,64,30,name);
 /*@ assert boolean_30: result==FALSE || result==TRUE; */
 /*@ assert unused_30: !\initialized(&unused[0]); */
 message[12]=0;result=nbnsCompareName((const NbnsHeader *)message,64,12,NULL);
 /*@ assert bad_label: result==FALSE; */
 message[12]=32;message[13]=0;message[14]='A';result=nbnsCompareName((const NbnsHeader *)message,64,12,NULL);
 /*@ assert bad_first_nibble: result==FALSE; */
 message[12]=32;
 message[13]='E';message[14]='B';name[0]='a';
 message[15]='E';message[16]='B';name[1]='a';
 message[17]='E';message[18]='B';name[2]='a';
 message[19]='E';message[20]='B';name[3]='a';
 message[21]='E';message[22]='B';name[4]='a';
 message[23]='E';message[24]='B';name[5]='a';
 message[25]='E';message[26]='B';name[6]='a';
 message[27]='E';message[28]='B';name[7]='a';
 message[29]='E';message[30]='B';name[8]='a';
 message[31]='E';message[32]='B';name[9]='a';
 message[33]='E';message[34]='B';name[10]='a';
 message[35]='E';message[36]='B';name[11]='a';
 message[37]='E';message[38]='B';name[12]='a';
 message[39]='E';message[40]='B';name[13]='a';
 message[41]='E';message[42]='B';name[14]='a';
 message[43]='A';message[44]='A';message[45]=0;
 result=nbnsCompareName((const NbnsHeader *)message,64,12,name);
 /*@ assert fifteen_bytes_match: result==TRUE; */
 name[0]='b';result=nbnsCompareName((const NbnsHeader *)message,64,12,name);
 /*@ assert case_mismatch: result==FALSE; */
 name[0]=0;message[13]='C';message[14]='A';result=nbnsCompareName((const NbnsHeader *)message,64,12,name);
 /*@ assert padding_stop: result==TRUE; */
 /*@ assert read_only_frame: message[12]==32 && message[13]=='C' && message[14]=='A' && name[0]==0; */
 char_t empty_name[1]={0};
 /*@ assert empty_reference_bound: \forall integer k; 0 <= k < 15 && (\forall integer j; 0 <= j < k ==> empty_name[j] != 0) ==> k == 0; */
 result=nbnsCompareName((const NbnsHeader *)message,64,12,empty_name);
 /*@ assert one_byte_reference: result==TRUE; */
 message[13]='E';message[14]='B';message[15]='C';message[16]='A';
 char_t short_name[2]={'a',0};
 /*@ assert short_reference_bound: \forall integer k; 0 <= k < 15 && (\forall integer j; 0 <= j < k ==> short_name[j] != 0) ==> k <= 1; */
 /*@ assert short_reference_initialized: \initialized(short_name + (0 .. 1)); */
 result=nbnsCompareName((const NbnsHeader *)message,64,12,short_name);
 /*@ assert short_reference: result==TRUE; */
 /*@ assert short_frames: empty_name[0]==0 && short_name[0]=='a' && short_name[1]==0; */
 /*@ assert unused_final: !\initialized(&unused[14]); */
}
