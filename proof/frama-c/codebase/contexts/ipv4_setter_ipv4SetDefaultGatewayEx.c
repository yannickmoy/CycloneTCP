#include "ipv4/ipv4.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 NetInterface interface;
 NetContext net;
 Ipv4Addr value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t arbitrary_index=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=ipv4SetDefaultGatewayEx(NULL,arbitrary_index,value);
 /*@ assert null_rejected: error == ERROR_INVALID_PARAMETER; */
 error=ipv4SetDefaultGatewayEx(&interface+1,UINT32_MAX,value);
 /*@ assert one_past_bad_index: error == ERROR_OUT_OF_RANGE; */
 error=ipv4SetDefaultGatewayEx(&interface+1,0,IPV4_MULTICAST_PREFIX);
 /*@ assert one_past_multicast: error == ERROR_INVALID_ADDRESS; */
 interface.netContext=&net;
 uint16_t saved=Frama_C_interval(0,65535);
 interface.ipv4Context.identification=saved;
 uint_t index=Frama_C_interval(0,IPV4_ADDR_LIST_SIZE-1);
 /*@ assert initial_slot_unwritten: !\initialized(&interface.ipv4Context.addrList[index].defaultGateway); */
 error=ipv4SetDefaultGatewayEx(&interface,index,value);
 if(ipv4IsMulticastAddr(value)) {
 /*@ assert multicast_rejected: error == ERROR_INVALID_ADDRESS; */
 /*@ assert rejected_storage_unwritten: !\initialized(&interface.ipv4Context.addrList[index].defaultGateway); */
 } else {
 /*@ assert arbitrary_stored: error == NO_ERROR && interface.ipv4Context.addrList[index].defaultGateway == value; */
 /*@ assert selected_initialized: \initialized(&interface.ipv4Context.addrList[index].defaultGateway); */
 }
 error=ipv4SetDefaultGatewayEx(&interface,index,0);
 /*@ assert zero_stored: error == NO_ERROR && interface.ipv4Context.addrList[index].defaultGateway == 0; */
 error=ipv4SetDefaultGatewayEx(&interface,index,UINT32_MAX);
 /*@ assert all_ones_stored: error == NO_ERROR && interface.ipv4Context.addrList[index].defaultGateway == UINT32_MAX; */
 /*@ assert identification_preserved: interface.ipv4Context.identification == saved; */
 /*@ assert mtu_unwritten: !\initialized(&interface.ipv4Context.linkMtu); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
}
