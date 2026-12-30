#include "core/net.h"
#include "ipv6/slaac.h"
#include <stdio.h>
_Static_assert(SLAAC_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED, "enabled bodies");
_Static_assert(SLAAC_TRACE_LEVEL==0 && NET_RTOS_SUPPORT==DISABLED, "original trace and OS");
_Static_assert(IPV6_ADDR_LIST_SIZE==3 && IPV6_DNS_SERVER_LIST_SIZE==2, "fixed profile");
#ifndef _OS_PORT_NONE_H
#error Actual no-RTOS profile required
#endif
int main(void) { printf("addr=%d dns=%d trace=%d rtos=%d\n",IPV6_ADDR_LIST_SIZE,IPV6_DNS_SERVER_LIST_SIZE,SLAAC_TRACE_LEVEL,NET_RTOS_SUPPORT);return 0; }
