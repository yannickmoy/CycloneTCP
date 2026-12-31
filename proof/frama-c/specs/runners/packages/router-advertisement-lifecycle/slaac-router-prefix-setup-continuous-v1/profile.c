#include "core/net.h"
#include "ipv6/slaac.h"
#include "ipv6/ndp.h"
#include <stdio.h>
#include <string.h>
_Static_assert(IPV6_SUPPORT == ENABLED, "IPv6 enabled");
_Static_assert(SLAAC_SUPPORT == ENABLED, "SLAAC enabled");
_Static_assert(SLAAC_TRACE_LEVEL == 4, "INFO actual body");
_Static_assert(sizeof(size_t) == 8, "x86_64 size_t");
#ifndef _OS_PORT_NONE_H
#error Actual noRTOS required
#endif
#if !defined(__linux__) || __BYTE_ORDER__ != __ORDER_LITTLE_ENDIAN__
#error Captured Linux little-endian required
#endif
int main(void) {
 if(strcmp(PRIuSIZE,"zu")) return 3;
 printf("{\"measured_sizes\":{\"IPV6_ADDR_LIST_SIZE\":%d,\"IPV6_PREFIX_LIST_SIZE\":%d,\"IPV6_ROUTER_LIST_SIZE\":%d,\"IPV6_DNS_SERVER_LIST_SIZE\":%d},\"SLAAC_TRACE_LEVEL\":%d,\"sizeof_size_t\":%zu,\"PRIuSIZE\":\"%s\",\"noRTOS\":true,\"IPV6_SUPPORT\":%d,\"SLAAC_SUPPORT\":%d,\"little_endian\":true,\"linux_clock\":true}\n", IPV6_ADDR_LIST_SIZE,IPV6_PREFIX_LIST_SIZE,IPV6_ROUTER_LIST_SIZE,IPV6_DNS_SERVER_LIST_SIZE,SLAAC_TRACE_LEVEL,sizeof(size_t),PRIuSIZE,IPV6_SUPPORT,SLAAC_SUPPORT);
 return 0;
}
