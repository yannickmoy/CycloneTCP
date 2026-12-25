#include "ipv4/ipv4.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(Ipv4Addr)==4 && sizeof(uint_t)==4,"Reviewed integer layouts");
#if MDNS_RESPONDER_SUPPORT == ENABLED
#error Baseline requires the documented disabled mDNS responder profile
#endif
#ifndef _OS_PORT_NONE_H
#error Baseline uses actual no-RTOS mutex bodies
#endif
void proofEvaGeneratedEntry(void){
 NetContext core;NetInterface iface;iface.netContext=&core;
 Ipv4Addr addr=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t index=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t e=ipv4SetHostAddrEx(&iface,index,addr);
 /*@ assert classification: e==(index>=IPV4_ADDR_LIST_SIZE ? ERROR_OUT_OF_RANGE : ipv4IsMulticastAddr(addr) ? ERROR_INVALID_ADDRESS : NO_ERROR); */
 /*@ assert assigned: e==NO_ERROR ==> iface.ipv4Context.addrList[index].addr==addr && iface.ipv4Context.addrList[index].conflict==FALSE && iface.ipv4Context.addrList[index].state==(addr==0 ? IPV4_ADDR_STATE_INVALID : IPV4_ADDR_STATE_VALID); */
 /*@ assert initialized: e==NO_ERROR ==> \initialized(&iface.ipv4Context.addrList[index].addr) && \initialized(&iface.ipv4Context.addrList[index].state) && \initialized(&iface.ipv4Context.addrList[index].conflict); */
 /*@ assert errors_untouched: e!=NO_ERROR ==> !\initialized(&iface.ipv4Context.addrList[0].addr) && !\initialized(&iface.ipv4Context.addrList[0].state) && !\initialized(&iface.ipv4Context.addrList[0].conflict); */
 e=ipv4SetHostAddrEx(NULL,index,addr);
 /*@ assert null: e==ERROR_INVALID_PARAMETER; */
 const NetInterface readonly={0};
 e=ipv4SetHostAddrEx((NetInterface *)&readonly,0,IPV4_ADDR(224,0,0,1));
 /*@ assert multicast_readonly: e==ERROR_INVALID_ADDRESS && readonly.netContext==NULL; */
 e=ipv4SetHostAddrEx((NetInterface *)&readonly,IPV4_ADDR_LIST_SIZE,0);
 /*@ assert bad_index_readonly: e==ERROR_OUT_OF_RANGE && readonly.netContext==NULL; */
 e=ipv4SetHostAddrEx(&iface,0,IPV4_BROADCAST_ADDR);
 /*@ assert broadcast_accepted: e==NO_ERROR && iface.ipv4Context.addrList[0].addr==IPV4_BROADCAST_ADDR && iface.ipv4Context.addrList[0].state==IPV4_ADDR_STATE_VALID && iface.ipv4Context.addrList[0].conflict==FALSE; */
 e=ipv4SetHostAddrEx(&iface,0,0);
 /*@ assert zero_invalidates: e==NO_ERROR && iface.ipv4Context.addrList[0].addr==0 && iface.ipv4Context.addrList[0].state==IPV4_ADDR_STATE_INVALID && iface.ipv4Context.addrList[0].conflict==FALSE; */
 const NetContext readonly_core={0};iface.netContext=(NetContext *)&readonly_core;
 e=ipv4SetHostAddrEx(&iface,0,0);
 /*@ assert readonly_core: e==NO_ERROR && iface.ipv4Context.addrList[0].addr==0 && iface.ipv4Context.addrList[0].state==IPV4_ADDR_STATE_INVALID; */
}
