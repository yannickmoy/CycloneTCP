#include "core/net.h"
#include "core/nic.h"
#include "ipv6/slaac.h"
#include <stdio.h>
_Static_assert(SLAAC_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED,"enabled");
_Static_assert(ETH_VLAN_SUPPORT==ENABLED && ETH_PORT_TAGGING_SUPPORT==ENABLED,"actual virtual profile");
_Static_assert(SLAAC_TRACE_LEVEL==0 && NET_RTOS_SUPPORT==DISABLED,"actual trace/noRTOS");
_Static_assert(IPV6_ADDR_LIST_SIZE==3 && IPV6_DNS_SERVER_LIST_SIZE==2,"actual sizes");
_Static_assert(HTONS(0xFE80)==0x80FE,"word prefix profile");
_Static_assert(sizeof(Eui64)==8 && sizeof(Ipv6Addr)==16,"actual union extents");
#ifndef _OS_PORT_NONE_H
#error actual noRTOS expected
#endif
int main(void) { return 0; }
