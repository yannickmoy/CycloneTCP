#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stddef.h>
void proofEvaGeneratedEntry(void) {
NetInterface interface;NetContext context;
 error_t other=Frama_C_interval((-2147483647-1),-1);
 ipv4UpdateErrorStats((NetInterface*)0,other);
 /*@ assert untouched_ignored: !\initialized(&interface.netContext); */
 interface.netContext=&context;
 interface.ipv4IfStats.inHdrErrors=4294967295U;context.ipv4SystemStats.inHdrErrors=4294967294U;
 ipv4UpdateErrorStats(&interface,ERROR_INVALID_HEADER);
 /*@ assert header: interface.ipv4IfStats.inHdrErrors==0 && context.ipv4SystemStats.inHdrErrors==4294967295U; */
 /*@ assert partial: !\initialized(&interface.ipv4IfStats.inAddrErrors) && !\initialized(&context.ipv4SystemStats.inAddrErrors); */
 interface.ipv4IfStats.inAddrErrors=4294967295U;context.ipv4SystemStats.inAddrErrors=17;
 uint32_t oldAddress=interface.ipv4IfStats.inAddrErrors;
 ipv4UpdateErrorStats(&interface,ERROR_INVALID_ADDRESS);
 /*@ assert address: interface.ipv4IfStats.inAddrErrors==(uint32_t)(oldAddress+1) && context.ipv4SystemStats.inAddrErrors==18; */
 interface.ipv4IfStats.inUnknownProtos=0;context.ipv4SystemStats.inUnknownProtos=4294967295U;
 ipv4UpdateErrorStats(&interface,ERROR_PROTOCOL_UNREACHABLE);
 /*@ assert protocol: interface.ipv4IfStats.inUnknownProtos==1 && context.ipv4SystemStats.inUnknownProtos==0; */
 interface.ipv4IfStats.inTruncatedPkts=4294967295U;context.ipv4SystemStats.inTruncatedPkts=0;
 ipv4UpdateErrorStats(&interface,ERROR_INVALID_LENGTH);
 /*@ assert length: interface.ipv4IfStats.inTruncatedPkts==0 && context.ipv4SystemStats.inTruncatedPkts==1; */
 /*@ assert unrelated: !\initialized(&interface.ipv4IfStats.inDelivers) && !\initialized(&context.ipv4SystemStats.inDelivers); */
 
}
