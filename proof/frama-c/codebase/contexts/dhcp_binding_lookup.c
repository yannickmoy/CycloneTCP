#include "dhcp/dhcp_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(Ipv4Addr)==4 && (Ipv4Addr)-1>0 && sizeof(DhcpServerBindingState)==4 && (DhcpServerBindingState)-1>0,"Reviewed address and state layout");
_Static_assert(DHCP_SERVER_MAX_CLIENTS==16,"Recorded table capacity");
void proofEvaGeneratedEntry(void) {
 DhcpServerContext context;
 uint_t k;
 /*@ loop invariant 0<=k<=DHCP_SERVER_MAX_CLIENTS;
     loop invariant \forall integer j;0<=j<k ==> context.clientBinding[j].state==DHCP_SERVER_BINDING_STATE_NONE;
     loop invariant \forall integer j;0<=j<k ==> \initialized(&context.clientBinding[j].state);
     loop assigns k,context.clientBinding[0 .. DHCP_SERVER_MAX_CLIENTS-1].state;
     loop variant DHCP_SERVER_MAX_CLIENTS-k;
 */
 for(k=0;k<DHCP_SERVER_MAX_CLIENTS;k++)context.clientBinding[k].state=DHCP_SERVER_BINDING_STATE_NONE;
 Ipv4Addr address=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 DhcpServerBinding *result=dhcpServerFindBindingByIpAddr(&context,address);
 /*@ assert unused_table_absent: result==\null; */
 /*@ assert unused_address_unwritten: !\initialized(&context.clientBinding[0].ipAddr); */
 context.clientBinding[15].state=DHCP_SERVER_BINDING_STATE_COMMITTED;
 context.clientBinding[15].ipAddr=address;
 result=dhcpServerFindBindingByIpAddr(&context,address);
 /*@ assert last_entry_found: result==&context.clientBinding[15]; */
 DhcpServerBindingState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.clientBinding[0].state=state;context.clientBinding[0].ipAddr=address;
 result=dhcpServerFindBindingByIpAddr(&context,address);
 /*@ assert first_duplicate: state!=DHCP_SERVER_BINDING_STATE_NONE ==> result==&context.clientBinding[0]; */
 /*@ assert unused_first_skipped: state==DHCP_SERVER_BINDING_STATE_NONE ==> result==&context.clientBinding[15]; */
 /*@ assert state_preserved: context.clientBinding[0].state==state; */
 /*@ assert address_preserved: context.clientBinding[0].ipAddr==address; */
 context.clientBinding[0].state=UINT32_MAX;
 result=dhcpServerFindBindingByIpAddr(&context,address);
 /*@ assert unnamed_state_used: result==&context.clientBinding[0]; */
 result=dhcpServerFindBindingByIpAddr(&context,address^1U);
 /*@ assert nonmatching_absent: result==\null; */
 /*@ assert inactive_ip_unwritten: !\initialized(&context.clientBinding[1].ipAddr); */
 /*@ assert timestamp_unwritten: !\initialized(&context.clientBinding[0].timestamp); */
 /*@ assert parent_unwritten: !\initialized(&context.netContext); */
 /*@ assert callback_unwritten: !\initialized(&context.addOptionsCallback); */
}
