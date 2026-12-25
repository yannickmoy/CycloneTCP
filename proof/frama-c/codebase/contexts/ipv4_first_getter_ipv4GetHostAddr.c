#include "ipv4/ipv4.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_ADDR_LIST_SIZE>=1,"First IPv4 slot exists");
_Static_assert(sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Full uint32 state domain");
void proofEvaGeneratedEntry(void) {
 NetInterface interface; NetContext net; Ipv4Addr output;
 error_t error=ipv4GetHostAddr(NULL,&output+1);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 error=ipv4GetHostAddr(&interface+1,NULL);
 /*@ assert null_output_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert output_still_unwritten: !\initialized(&output); */
 interface.netContext=&net;
 uint16_t saved=Frama_C_interval(0,65535); interface.ipv4Context.identification=saved;
 uint_t index=0;
 Ipv4Addr value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 Ipv4AddrState state=(Ipv4AddrState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv4Context.addrList[index].state=state;
 if(state == IPV4_ADDR_STATE_VALID) interface.ipv4Context.addrList[index].addr=value;
 error=ipv4GetHostAddr(&interface,&output);
 /*@ assert arbitrary_read: error == NO_ERROR && output == (state == IPV4_ADDR_STATE_VALID ? value : 0); */
 /*@ assert output_initialized: \initialized(&output); */
 error=ipv4GetHostAddr(&interface,&interface.ipv4Context.addrList[index].addr);
 /*@ assert self_alias_read: error == NO_ERROR && interface.ipv4Context.addrList[index].addr == (state == IPV4_ADDR_STATE_VALID ? value : 0); */
 /*@ assert self_alias_initialized: \initialized(&interface.ipv4Context.addrList[index].addr); */
 /*@ assert id_initially_unwritten: !\initialized(&interface.id); */
 error=ipv4GetHostAddr(&interface,&interface.id);
 /*@ assert cross_field_alias_read: error == NO_ERROR && interface.id == (state == IPV4_ADDR_STATE_VALID ? value : 0); */
 /*@ assert identification_preserved: interface.ipv4Context.identification == saved; */
 /*@ assert mtu_unwritten: !\initialized(&interface.ipv4Context.linkMtu); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
}
