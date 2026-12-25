#include "core/tcp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(TcpHeader)==20 && sizeof(TcpOption)==2 && sizeof(size_t)==8 && TCP_MAX_HEADER_LENGTH==60 && TCP_OPTION_END==0 && TCP_OPTION_NOP==1,"Reviewed TCP layout");
void proofEvaGeneratedEntry(void){
 uint8_t bytes[60];TcpHeader *segment=(TcpHeader *)bytes;const TcpOption *answer;
 uint8_t kind=(uint8_t)Frama_C_interval(0,255);
 bytes[0]=(uint8_t)Frama_C_interval(0,255);
 bytes[1]=(uint8_t)Frama_C_interval(0,255);
 bytes[2]=(uint8_t)Frama_C_interval(0,255);
 bytes[3]=(uint8_t)Frama_C_interval(0,255);
 bytes[4]=(uint8_t)Frama_C_interval(0,255);
 bytes[5]=(uint8_t)Frama_C_interval(0,255);
 bytes[6]=(uint8_t)Frama_C_interval(0,255);
 bytes[7]=(uint8_t)Frama_C_interval(0,255);
 bytes[8]=(uint8_t)Frama_C_interval(0,255);
 bytes[9]=(uint8_t)Frama_C_interval(0,255);
 bytes[10]=(uint8_t)Frama_C_interval(0,255);
 bytes[11]=(uint8_t)Frama_C_interval(0,255);
 bytes[12]=(uint8_t)Frama_C_interval(0,255);
 bytes[13]=(uint8_t)Frama_C_interval(0,255);
 bytes[14]=(uint8_t)Frama_C_interval(0,255);
 bytes[15]=(uint8_t)Frama_C_interval(0,255);
 bytes[16]=(uint8_t)Frama_C_interval(0,255);
 bytes[17]=(uint8_t)Frama_C_interval(0,255);
 bytes[18]=(uint8_t)Frama_C_interval(0,255);
 bytes[19]=(uint8_t)Frama_C_interval(0,255);
 bytes[20]=(uint8_t)Frama_C_interval(0,255);
 bytes[21]=(uint8_t)Frama_C_interval(0,255);
 bytes[22]=(uint8_t)Frama_C_interval(0,255);
 bytes[23]=(uint8_t)Frama_C_interval(0,255);
 bytes[24]=(uint8_t)Frama_C_interval(0,255);
 bytes[25]=(uint8_t)Frama_C_interval(0,255);
 bytes[26]=(uint8_t)Frama_C_interval(0,255);
 bytes[27]=(uint8_t)Frama_C_interval(0,255);
 bytes[28]=(uint8_t)Frama_C_interval(0,255);
 bytes[29]=(uint8_t)Frama_C_interval(0,255);
 bytes[30]=(uint8_t)Frama_C_interval(0,255);
 bytes[31]=(uint8_t)Frama_C_interval(0,255);
 bytes[32]=(uint8_t)Frama_C_interval(0,255);
 bytes[33]=(uint8_t)Frama_C_interval(0,255);
 bytes[34]=(uint8_t)Frama_C_interval(0,255);
 bytes[35]=(uint8_t)Frama_C_interval(0,255);
 bytes[36]=(uint8_t)Frama_C_interval(0,255);
 bytes[37]=(uint8_t)Frama_C_interval(0,255);
 bytes[38]=(uint8_t)Frama_C_interval(0,255);
 bytes[39]=(uint8_t)Frama_C_interval(0,255);
 bytes[40]=(uint8_t)Frama_C_interval(0,255);
 bytes[41]=(uint8_t)Frama_C_interval(0,255);
 bytes[42]=(uint8_t)Frama_C_interval(0,255);
 bytes[43]=(uint8_t)Frama_C_interval(0,255);
 bytes[44]=(uint8_t)Frama_C_interval(0,255);
 bytes[45]=(uint8_t)Frama_C_interval(0,255);
 bytes[46]=(uint8_t)Frama_C_interval(0,255);
 bytes[47]=(uint8_t)Frama_C_interval(0,255);
 bytes[48]=(uint8_t)Frama_C_interval(0,255);
 bytes[49]=(uint8_t)Frama_C_interval(0,255);
 bytes[50]=(uint8_t)Frama_C_interval(0,255);
 bytes[51]=(uint8_t)Frama_C_interval(0,255);
 bytes[52]=(uint8_t)Frama_C_interval(0,255);
 bytes[53]=(uint8_t)Frama_C_interval(0,255);
 bytes[54]=(uint8_t)Frama_C_interval(0,255);
 bytes[55]=(uint8_t)Frama_C_interval(0,255);
 bytes[56]=(uint8_t)Frama_C_interval(0,255);
 bytes[57]=(uint8_t)Frama_C_interval(0,255);
 bytes[58]=(uint8_t)Frama_C_interval(0,255);
 bytes[59]=(uint8_t)Frama_C_interval(0,255);
 segment->dataOffset=(uint8_t)Frama_C_interval(0,5);answer=tcpGetOption(segment,kind);
 /*@ assert short_header: answer==\null; */
 segment->dataOffset=15;bytes[20]=0;answer=tcpGetOption(segment,kind);
 /*@ assert end_marker: answer==\null; */
 bytes[20]=3;bytes[21]=0;answer=tcpGetOption(segment,3);
 /*@ assert zero_length: answer==\null; */
 bytes[21]=1;answer=tcpGetOption(segment,3);
 /*@ assert one_length: answer==\null; */
 bytes[21]=255;answer=tcpGetOption(segment,3);
 /*@ assert oversized: answer==\null; */
 bytes[21]=2;bytes[22]=3;bytes[23]=2;bytes[24]=4;bytes[25]=2;bytes[26]=0;
 answer=tcpGetOption(segment,3);
 /*@ assert first_duplicate: (const uint8_t *)answer==&bytes[20]; */
 answer=tcpGetOption(segment,4);
 /*@ assert later_match: (const uint8_t *)answer==&bytes[24]; */
 answer=tcpGetOption(segment,5);
 /*@ assert absent: answer==\null; */
 answer=tcpGetOption(segment,0);
 /*@ assert end_not_returned: answer==\null; */
 answer=tcpGetOption(segment,1);
 /*@ assert nop_not_returned: answer==\null; */
 bytes[20]=1;bytes[21]=4;bytes[22]=2;bytes[23]=0;
 answer=tcpGetOption(segment,4);
 /*@ assert nop_skipped: (const uint8_t *)answer==&bytes[21]; */
 /*@ assert frame: bytes[20]==1 && bytes[21]==4 && bytes[22]==2 && bytes[23]==0; */
 segment->dataOffset=6;bytes[23]=5;answer=tcpGetOption(segment,5);
 /*@ assert truncated_tail: answer==\null; */
 answer=tcpGetOption(segment,kind);
 /*@ assert selected: answer==\null || (const uint8_t *)answer==&bytes[21]; */
 /*@ assert initialized_result: answer!=\null ==> \initialized((const uint8_t *)answer+(0 .. 1)); */
}
