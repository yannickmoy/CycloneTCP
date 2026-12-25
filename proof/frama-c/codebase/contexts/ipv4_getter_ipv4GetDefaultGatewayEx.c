#include "ipv4/ipv4.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 NetInterface interface; NetContext net; Ipv4Addr output;
 uint_t arbitrary_index=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=ipv4GetDefaultGatewayEx(NULL,arbitrary_index,&output+1);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 error=ipv4GetDefaultGatewayEx(&interface+1,arbitrary_index,NULL);
 /*@ assert null_output_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert output_still_unwritten: !\initialized(&output); */
 error=ipv4GetDefaultGatewayEx(&interface+1,UINT32_MAX,&output);
 /*@ assert bad_index_zero: error == ERROR_OUT_OF_RANGE && output == 0; */
 /*@ assert bad_index_initialized: \initialized(&output); */
 interface.netContext=&net;
 uint16_t saved=Frama_C_interval(0,65535); interface.ipv4Context.identification=saved;
 uint_t index=Frama_C_interval(0,IPV4_ADDR_LIST_SIZE-1);
 Ipv4Addr value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv4Context.addrList[index].defaultGateway=value;
 error=ipv4GetDefaultGatewayEx(&interface,index,&output);
 /*@ assert arbitrary_read: error == NO_ERROR && output == value; */
 /*@ assert output_initialized: \initialized(&output); */
 error=ipv4GetDefaultGatewayEx(&interface,index,&interface.ipv4Context.addrList[index].defaultGateway);
 /*@ assert self_alias_read: error == NO_ERROR && interface.ipv4Context.addrList[index].defaultGateway == value; */
 /*@ assert self_alias_initialized: \initialized(&interface.ipv4Context.addrList[index].defaultGateway); */
 /*@ assert id_initially_unwritten: !\initialized(&interface.id); */
 error=ipv4GetDefaultGatewayEx(&interface,index,&interface.id);
 /*@ assert cross_field_alias_read: error == NO_ERROR && interface.id == value; */
 /*@ assert identification_preserved: interface.ipv4Context.identification == saved; */
 /*@ assert mtu_unwritten: !\initialized(&interface.ipv4Context.linkMtu); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
}
