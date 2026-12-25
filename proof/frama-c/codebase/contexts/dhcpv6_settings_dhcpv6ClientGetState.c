#include "dhcpv6/dhcpv6_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Dhcpv6State)==4 && (Dhcpv6State)-1>0 && sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed DHCPv6 scalar layout");
void proofEvaGeneratedEntry(void) {
 Dhcpv6ClientContext context;NetContext net;context.netContext=&net;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.configStartTime=marker;
 Dhcpv6State state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.state=state;
 Dhcpv6State result=dhcpv6ClientGetState(&context);
 /*@ assert exact_state: result==state; */
 /*@ assert state_preserved: context.state==state; */
 context.state=DHCPV6_STATE_INIT;result=dhcpv6ClientGetState(&context);
 /*@ assert state_DHCPV6_STATE_INIT: result==DHCPV6_STATE_INIT; */
 context.state=DHCPV6_STATE_BOUND;result=dhcpv6ClientGetState(&context);
 /*@ assert state_DHCPV6_STATE_BOUND: result==DHCPV6_STATE_BOUND; */
 context.state=UINT32_MAX;result=dhcpv6ClientGetState(&context);
 /*@ assert state_UINT32_MAX: result==UINT32_MAX; */
 /*@ assert timestamp_preserved: context.configStartTime==marker; */
 /*@ assert parent_preserved: context.netContext==&net; */
 /*@ assert unwritten_context_running: !\initialized(&context.running); */
 /*@ assert unwritten_context_interface: !\initialized(&context.interface); */
 /*@ assert unwritten_context_stateChangeEvent: !\initialized(&context.stateChangeEvent); */
 /*@ assert unwritten_net_mutex: !\initialized(&net.mutex); */
}
