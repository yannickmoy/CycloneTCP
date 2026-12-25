#include "dhcpv6/dhcpv6_relay.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 Dhcpv6RelayContext context;
 char pattern=(char)Frama_C_interval(CHAR_MIN,CHAR_MAX);
 dhcpv6RelayDeinit(NULL);
 dhcpv6RelayDeinit(&context);
 /*@ assert initialized_0: \initialized((char *)&context+(0..sizeof(context)-1)); */
 /*@ assert zero_0: \forall integer k;0<=k<sizeof(context) ==> ((char *)&context)[k]==0; */
 osMemset(&context,pattern,sizeof context);
 dhcpv6RelayDeinit(&context);
 /*@ assert initialized_1: \initialized((char *)&context+(0..sizeof(context)-1)); */
 /*@ assert zero_1: \forall integer k;0<=k<sizeof(context) ==> ((char *)&context)[k]==0; */
 dhcpv6RelayDeinit(&context);
 /*@ assert initialized_2: \initialized((char *)&context+(0..sizeof(context)-1)); */
 /*@ assert zero_2: \forall integer k;0<=k<sizeof(context) ==> ((char *)&context)[k]==0; */
}
