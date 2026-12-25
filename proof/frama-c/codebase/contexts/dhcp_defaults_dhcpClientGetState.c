#include "dhcp/dhcp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(DhcpState)==4 && (DhcpState)-1>0 && sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed DHCP scalar layout");
void proofEvaGeneratedEntry(void) {
 DhcpClientContext context;NetContext net;context.netContext=&net;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.configStartTime=marker;
 DhcpState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.state=state;
 DhcpState result=dhcpClientGetState(&context);
 /*@ assert exact_state: result==state; */
 /*@ assert state_preserved: context.state==state; */
 context.state=DHCP_STATE_INIT;result=dhcpClientGetState(&context);
 /*@ assert state_DHCP_STATE_INIT: result==DHCP_STATE_INIT; */
 context.state=DHCP_STATE_BOUND;result=dhcpClientGetState(&context);
 /*@ assert state_DHCP_STATE_BOUND: result==DHCP_STATE_BOUND; */
 context.state=UINT32_MAX;result=dhcpClientGetState(&context);
 /*@ assert state_UINT32_MAX: result==UINT32_MAX; */
 /*@ assert timestamp_preserved: context.configStartTime==marker; */
 /*@ assert parent_preserved: context.netContext==&net; */
 /*@ assert unwritten_context_running: !\initialized(&context.running); */
 /*@ assert unwritten_context_interface: !\initialized(&context.interface); */
 /*@ assert unwritten_context_stateChangeEvent: !\initialized(&context.stateChangeEvent); */
 /*@ assert unwritten_net_mutex: !\initialized(&net.mutex); */
}
