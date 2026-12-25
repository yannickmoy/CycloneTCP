#include "ipv6/ipv6_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 uint8_t a=Frama_C_interval(0,255), b=Frama_C_interval(0,255);
 uint8_t c=Frama_C_interval(0,255), d=Frama_C_interval(0,255);
 Ipv6Addr ip;
 MacAddr output;
 ip.b[0]=255; ip.b[12]=a; ip.b[13]=b; ip.b[14]=c; ip.b[15]=d;
 error_t error=ipv6MapMulticastAddrToMac(&ip,&output);
 /*@ assert success: error == NO_ERROR; */
 /*@ assert prefix: output.b[0] == 0x33 && output.b[1] == 0x33; */
 /*@ assert suffix: output.b[2] == a && output.b[3] == b && output.b[4] == c && output.b[5] == d; */
 /*@ assert initialized_output: \initialized(output.b + (0 .. 5)); */
 /*@ assert input_gap_unwritten: !\initialized(&ip.b[1]); */
 Ipv6Addr invalid;
 invalid.b[0]=Frama_C_interval(0,254);
 error=ipv6MapMulticastAddrToMac(&invalid,NULL);
 /*@ assert null_on_invalid: error == ERROR_INVALID_ADDRESS; */
 error=ipv6MapMulticastAddrToMac(&invalid,&output+1);
 /*@ assert one_past_on_invalid: error == ERROR_INVALID_ADDRESS; */
 error=ipv6MapMulticastAddrToMac(&invalid,&output);
 /*@ assert invalid_error: error == ERROR_INVALID_ADDRESS; */
 /*@ assert invalid_preserves_output: output.b[5] == d; */
 /*@ assert invalid_tail_unwritten: !\initialized(&invalid.b[15]); */
 union { Ipv6Addr ip; MacAddr mac; } same;
 same.ip.b[0]=255; same.ip.b[12]=a; same.ip.b[13]=b; same.ip.b[14]=c; same.ip.b[15]=d;
 error=ipv6MapMulticastAddrToMac(&same.ip,&same.mac);
 /*@ assert same_base: error == NO_ERROR && same.mac.b[0] == 51 && same.mac.b[1] == 51; */
 /*@ assert same_base_suffix: same.mac.b[2] == a && same.mac.b[3] == b && same.mac.b[4] == c && same.mac.b[5] == d; */
 union { Ipv6Addr ip; struct { uint8_t pad[12]; MacAddr mac; } out; } overlap;
 overlap.ip.b[0]=255; overlap.ip.b[12]=a; overlap.ip.b[13]=b; overlap.ip.b[14]=c; overlap.ip.b[15]=d;
 error=ipv6MapMulticastAddrToMac(&overlap.ip,&overlap.out.mac);
 /*@ assert shifted_overlap: error == NO_ERROR; */
 /*@ assert shifted_values: overlap.out.mac.b[0] == 51 && overlap.out.mac.b[1] == 51 && overlap.out.mac.b[2] == 51 && overlap.out.mac.b[3] == 51 && overlap.out.mac.b[4] == 51 && overlap.out.mac.b[5] == 51; */
 /*@ assert shifted_initialized: \initialized(overlap.out.mac.b + (0 .. 5)); */
}
