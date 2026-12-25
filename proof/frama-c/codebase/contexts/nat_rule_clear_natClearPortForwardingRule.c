#include "nat/nat.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
#if !defined(USE_NO_RTOS)
#error Requires pinned no-RTOS lock bodies
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv4Protocol)==4,"Reviewed integer layout");
void proofEvaGeneratedEntry(void) {
 NatContext context;NetContext net;
 uint_t index=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=natClearPortForwardingRule(NULL,index);
 /*@ assert null_error: error==ERROR_INVALID_PARAMETER; */
 /*@ assert null_count_unread: !\initialized(&context.numPortForwardingRules); */
 context.numPortForwardingRules=0;
 {uint_t errorIndex=index;
 /*@ assert empty_bound: context.numPortForwardingRules<=errorIndex; */
 error=natClearPortForwardingRule(&context,errorIndex);
 /*@ assert empty_error: error==ERROR_INVALID_PARAMETER; */
 /*@ assert empty_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert empty_net_unread: !\initialized(&context.netContext); */
 }
 context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 {uint_t errorIndex=UINT32_MAX;
 /*@ assert full_count_bound: context.numPortForwardingRules<=errorIndex; */
 error=natClearPortForwardingRule(&context,errorIndex);
 /*@ assert full_count_error: error==ERROR_INVALID_PARAMETER; */
 /*@ assert full_count_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert full_count_net_unread: !\initialized(&context.netContext); */
 }
 context.numPortForwardingRules=4;
 {uint_t errorIndex=Frama_C_unsigned_long_long_interval(4,UINT32_MAX);
 /*@ assert four_bound: context.numPortForwardingRules<=errorIndex; */
 error=natClearPortForwardingRule(&context,errorIndex);
 /*@ assert four_error: error==ERROR_INVALID_PARAMETER; */
 /*@ assert four_rules_unread: !\initialized(&context.portForwardingRules); */
 /*@ assert four_net_unread: !\initialized(&context.netContext); */
 }
 context.netContext=&net;
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 rules[1].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natClearPortForwardingRule(&context,0);
 /*@ assert slot0_ok: error==NO_ERROR; */
 /*@ assert slot0_protocol: rules[0].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert slot0_initialized: \initialized(&rules[0].protocol); */
 /*@ assert slot0_other_unwritten: !\initialized(&rules[0].publicPortMin); */
 /*@ assert slot0_parent: context.netContext==&net; */
 /*@ assert slot0_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert slot0_frame2: rules[2].protocol==UINT32_MAX; */
 /*@ assert slot0_frame3: rules[3].protocol==UINT32_MAX; */
 error=natClearPortForwardingRule(&context,0);
 /*@ assert slot0_repeat: error==NO_ERROR && rules[0].protocol==IPV4_PROTOCOL_NONE; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(2,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natClearPortForwardingRule(&context,1);
 /*@ assert slot1_ok: error==NO_ERROR; */
 /*@ assert slot1_protocol: rules[1].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert slot1_initialized: \initialized(&rules[1].protocol); */
 /*@ assert slot1_other_unwritten: !\initialized(&rules[1].publicPortMin); */
 /*@ assert slot1_parent: context.netContext==&net; */
 /*@ assert slot1_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert slot1_frame2: rules[2].protocol==UINT32_MAX; */
 /*@ assert slot1_frame3: rules[3].protocol==UINT32_MAX; */
 error=natClearPortForwardingRule(&context,1);
 /*@ assert slot1_repeat: error==NO_ERROR && rules[1].protocol==IPV4_PROTOCOL_NONE; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(3,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[1].protocol=UINT32_MAX;
 rules[3].protocol=UINT32_MAX;
 error=natClearPortForwardingRule(&context,2);
 /*@ assert slot2_ok: error==NO_ERROR; */
 /*@ assert slot2_protocol: rules[2].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert slot2_initialized: \initialized(&rules[2].protocol); */
 /*@ assert slot2_other_unwritten: !\initialized(&rules[2].publicPortMin); */
 /*@ assert slot2_parent: context.netContext==&net; */
 /*@ assert slot2_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert slot2_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert slot2_frame3: rules[3].protocol==UINT32_MAX; */
 error=natClearPortForwardingRule(&context,2);
 /*@ assert slot2_repeat: error==NO_ERROR && rules[2].protocol==IPV4_PROTOCOL_NONE; */
 }
 {
 NatPortForwardingRule rules[4];context.portForwardingRules=rules;context.numPortForwardingRules=Frama_C_unsigned_long_long_interval(4,UINT32_MAX);
 rules[0].protocol=UINT32_MAX;
 rules[1].protocol=UINT32_MAX;
 rules[2].protocol=UINT32_MAX;
 error=natClearPortForwardingRule(&context,3);
 /*@ assert slot3_ok: error==NO_ERROR; */
 /*@ assert slot3_protocol: rules[3].protocol==IPV4_PROTOCOL_NONE; */
 /*@ assert slot3_initialized: \initialized(&rules[3].protocol); */
 /*@ assert slot3_other_unwritten: !\initialized(&rules[3].publicPortMin); */
 /*@ assert slot3_parent: context.netContext==&net; */
 /*@ assert slot3_frame0: rules[0].protocol==UINT32_MAX; */
 /*@ assert slot3_frame1: rules[1].protocol==UINT32_MAX; */
 /*@ assert slot3_frame2: rules[2].protocol==UINT32_MAX; */
 error=natClearPortForwardingRule(&context,3);
 /*@ assert slot3_repeat: error==NO_ERROR && rules[3].protocol==IPV4_PROTOCOL_NONE; */
 }
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
 /*@ assert sessions_unread: !\initialized(&context.sessions); */
}
