#include "ipv6/ipv6_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#ifdef IPV6_CHANGE_ADDR_STATE_HOOK
#error This review uses the default hook-free configuration
#endif
_Static_assert(sizeof(Ipv6AddrState)==4,"Reviewed uint32 enum representation");
void proofEvaGeneratedEntry(void) {
 Ipv6AddrEntry entry;
 Ipv6AddrState oldState=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 Ipv6AddrState newState=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 entry.state=oldState;
 ipv6ChangeAddrState(&entry,newState);
 /*@ assert exact: entry.state==newState; */
 /*@ assert initialized: \initialized(&entry.state); */
 /*@ assert preferred_unread: !\initialized(&entry.preferredLifetime); */
 /*@ assert metadata_unread: !\initialized(&entry.validLifetime); */
 ipv6ChangeAddrState(&entry,newState);
 /*@ assert same_state: entry.state==newState; */
 const Ipv6AddrEntry *view=&entry;
 ipv6ChangeAddrState((Ipv6AddrEntry *)view,view->state);
 /*@ assert const_view_unchanged: view->state==newState; */
}
