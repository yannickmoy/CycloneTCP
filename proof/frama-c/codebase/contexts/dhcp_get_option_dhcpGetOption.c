#include "dhcp/dhcp_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(DhcpMessage)==240 && sizeof(DhcpOption)==2 && sizeof(size_t)==8 && DHCP_OPT_PAD==0 && DHCP_OPT_END==255,"Reviewed DHCP layout");
void proofEvaGeneratedEntry(void) {
 uint8_t bytes[256];DhcpMessage *message=(DhcpMessage *)bytes;DhcpOption *answer;
 uint8_t selector=(uint8_t)Frama_C_interval(0,255);
 size_t shortLength=(size_t)Frama_C_interval(0,240);
 answer=dhcpGetOption(NULL,shortLength,selector);
 /*@ assert short_null: answer==\null; */
 answer=dhcpGetOption((DhcpMessage *)(bytes+256),240,selector);
 /*@ assert empty_one_past: answer==\null; */
 bytes[240]=(uint8_t)Frama_C_interval(0,255);
 bytes[241]=(uint8_t)Frama_C_interval(0,255);
 bytes[242]=(uint8_t)Frama_C_interval(0,255);
 bytes[243]=(uint8_t)Frama_C_interval(0,255);
 bytes[244]=(uint8_t)Frama_C_interval(0,255);
 bytes[245]=(uint8_t)Frama_C_interval(0,255);
 bytes[246]=(uint8_t)Frama_C_interval(0,255);
 bytes[247]=(uint8_t)Frama_C_interval(0,255);
 bytes[248]=(uint8_t)Frama_C_interval(0,255);
 bytes[249]=(uint8_t)Frama_C_interval(0,255);
 bytes[250]=(uint8_t)Frama_C_interval(0,255);
 bytes[251]=(uint8_t)Frama_C_interval(0,255);
 bytes[252]=(uint8_t)Frama_C_interval(0,255);
 bytes[253]=(uint8_t)Frama_C_interval(0,255);
 bytes[254]=(uint8_t)Frama_C_interval(0,255);
 bytes[255]=(uint8_t)Frama_C_interval(0,255);
 answer=dhcpGetOption(message,241,selector);
 /*@ assert one_option_byte: answer==\null; */
 bytes[240]=255;answer=dhcpGetOption(message,256,selector);
 /*@ assert end_marker: answer==\null; */
 bytes[240]=3;bytes[241]=255;answer=dhcpGetOption(message,256,3);
 /*@ assert truncated_first: answer==\null; */
 bytes[241]=0;bytes[242]=3;bytes[243]=0;bytes[244]=4;bytes[245]=1;bytes[246]=77;bytes[247]=255;
 answer=dhcpGetOption(message,256,3);
 /*@ assert first_duplicate: (uint8_t *)answer==&bytes[240]; */
 answer=dhcpGetOption(message,256,4);
 /*@ assert later_match: (uint8_t *)answer==&bytes[244]; */
 answer=dhcpGetOption(message,256,5);
 /*@ assert absent: answer==\null; */
 answer=dhcpGetOption(message,256,0);
 /*@ assert pad_not_returned: answer==\null; */
 answer=dhcpGetOption(message,256,255);
 /*@ assert end_not_returned: answer==\null; */
 bytes[240]=0;bytes[241]=4;bytes[242]=0;bytes[243]=255;
 answer=dhcpGetOption(message,256,4);
 /*@ assert padding_skipped: (uint8_t *)answer==&bytes[241]; */
 /*@ assert frame: bytes[240]==0 && bytes[241]==4 && bytes[242]==0 && bytes[243]==255 && bytes[246]==77; */
 bytes[243]=5;bytes[244]=255;answer=dhcpGetOption(message,256,5);
 /*@ assert truncated_tail: answer==\null; */
 answer=dhcpGetOption(message,256,selector);
 /*@ assert selected: answer==\null || (uint8_t *)answer==&bytes[241]; */
 /*@ assert initialized_result: answer!=\null ==> \initialized((uint8_t *)answer+(0 .. 1)); */
}
