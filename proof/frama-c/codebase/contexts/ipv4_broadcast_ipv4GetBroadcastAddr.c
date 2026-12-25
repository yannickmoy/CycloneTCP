#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot unsigned-state profile");
void proofEvaGeneratedEntry(void) {
 NetInterface interface,aliased;Ipv4Addr output;error_t result;
 result=ipv4GetBroadcastAddr(NULL,&output+1);
 /*@ assert null_interface: result==ERROR_INVALID_PARAMETER; */
 result=ipv4GetBroadcastAddr(&interface+1,NULL);
 /*@ assert null_output: result==ERROR_INVALID_PARAMETER; */
 /*@ assert error_unwritten: !\initialized(&output); */
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;
 result=ipv4GetBroadcastAddr(&interface,&output+1);
 /*@ assert absent: result==ERROR_NO_ADDRESS; */
 /*@ assert unused_address: !\initialized(&interface.ipv4Context.addrList[0].addr); */
 /*@ assert unused_mask: !\initialized(&interface.ipv4Context.addrList[0].subnetMask); */
 Ipv4AddrState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 Ipv4Addr address=Frama_C_unsigned_long_long_interval(0,UINT32_MAX),mask=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv4Context.addrList[0].state=state;interface.ipv4Context.addrList[0].addr=address;interface.ipv4Context.addrList[0].subnetMask=mask;
 if(state==IPV4_ADDR_STATE_INVALID)result=ipv4GetBroadcastAddr(&interface,&output);
 else result=ipv4GetBroadcastAddr(&interface,&output);
 /*@ assert exact: result==(state==IPV4_ADDR_STATE_INVALID?ERROR_NO_ADDRESS:NO_ERROR); */
 /*@ assert value: state!=IPV4_ADDR_STATE_INVALID ==> output==(address | (Ipv4Addr)~mask); */
 /*@ assert initialized: state!=IPV4_ADDR_STATE_INVALID ==> \initialized(&output); */
 /*@ assert input_frame: interface.ipv4Context.addrList[0].state==state && interface.ipv4Context.addrList[0].addr==address && interface.ipv4Context.addrList[0].subnetMask==mask; */
 aliased.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_TENTATIVE;aliased.ipv4Context.addrList[0].addr=address;
 result=ipv4GetBroadcastAddr(&aliased,&aliased.ipv4Context.addrList[0].subnetMask);
 /*@ assert mask_alias: result==NO_ERROR && aliased.ipv4Context.addrList[0].subnetMask==UINT32_MAX; */
 /*@ assert mask_initialized: \initialized(&aliased.ipv4Context.addrList[0].subnetMask); */
 /*@ assert alias_frame: aliased.ipv4Context.addrList[0].addr==address && aliased.ipv4Context.addrList[0].state==IPV4_ADDR_STATE_TENTATIVE; */
 aliased.ipv4Context.addrList[0].subnetMask=mask;
 result=ipv4GetBroadcastAddr(&aliased,&aliased.ipv4Context.addrList[0].addr);
 /*@ assert address_alias: result==NO_ERROR && aliased.ipv4Context.addrList[0].addr==(address | (Ipv4Addr)~mask); */
 /*@ assert mask_preserved: aliased.ipv4Context.addrList[0].subnetMask==mask; */
 /*@ assert unrelated_unwritten: !\initialized(&interface.netContext) && !\initialized(&aliased.netContext); */
}
