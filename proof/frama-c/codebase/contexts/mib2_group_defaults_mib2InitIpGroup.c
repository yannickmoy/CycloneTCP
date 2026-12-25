#include "mibs/mib2_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(MIB2_SUPPORT==ENABLED,"Substantive MIB-II profile");
void proofEvaGeneratedEntry(void) {
 struct { uint32_t left;Mib2IpGroup group;uint32_t right; } box;
 uint32_t left=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX),right=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.left=left;box.right=right;
 mib2InitIpGroup(&box.group);
 /*@ assert fresh_defaults: box.group.ipForwarding==MIB2_IP_FORWARDING_DISABLED && box.group.ipDefaultTTL==IPV4_DEFAULT_TTL && box.group.ipReasmTimeout==IPV4_FRAG_TIME_TO_LIVE / 1000; */
 /*@ assert fresh_initialized: \initialized(&box.group.ipForwarding) && \initialized(&box.group.ipDefaultTTL) && \initialized(&box.group.ipReasmTimeout); */
 /*@ assert untouched_unwritten: !\initialized(&box.group.ipRoutingDiscards); */
 /*@ assert fresh_guards: box.left==left && box.right==right; */
 box.group.ipForwarding=(int32_t)Frama_C_interval(INT32_MIN,INT32_MAX);
 box.group.ipDefaultTTL=(int32_t)Frama_C_interval(INT32_MIN,INT32_MAX);
 box.group.ipReasmTimeout=(int32_t)Frama_C_interval(INT32_MIN,INT32_MAX);
 uint32_t old_ipRoutingDiscards=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);box.group.ipRoutingDiscards=old_ipRoutingDiscards;
 mib2InitIpGroup(&box.group);
 /*@ assert reset_defaults: box.group.ipForwarding==MIB2_IP_FORWARDING_DISABLED && box.group.ipDefaultTTL==IPV4_DEFAULT_TTL && box.group.ipReasmTimeout==IPV4_FRAG_TIME_TO_LIVE / 1000; */
 /*@ assert counters_frame: box.group.ipRoutingDiscards==old_ipRoutingDiscards; */
 /*@ assert reset_guards: box.left==left && box.right==right; */
 mib2InitIpGroup(&box.group);
 /*@ assert repeat_defaults: box.group.ipForwarding==MIB2_IP_FORWARDING_DISABLED && box.group.ipDefaultTTL==IPV4_DEFAULT_TTL && box.group.ipReasmTimeout==IPV4_FRAG_TIME_TO_LIVE / 1000; */
 /*@ assert repeat_counters_frame: box.group.ipRoutingDiscards==old_ipRoutingDiscards; */
 /*@ assert repeat_guards: box.left==left && box.right==right; */
}
