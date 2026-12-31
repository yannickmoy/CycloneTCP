#include "core/net.h"
#include "ipv6/icmpv6.h"
#include <stdio.h>
#include <stdint.h>
_Static_assert(IPV6_SUPPORT == ENABLED, "IPv6 body required");
_Static_assert(ICMPV6_TRACE_LEVEL == 5, "DEBUG body required");
_Static_assert(sizeof(Icmpv6Header)==4, "header extent");
_Static_assert(sizeof(Icmpv6EchoMessage)==8, "echo fixed header extent");
int main(void) {
 uint16_t endian=1;
 printf("{\"ICMPV6_TRACE_LEVEL\":%d,\"IPV6_SUPPORT\":%d,\"sizeof_size_t\":%zu,\"sizeof_header\":%zu,\"sizeof_echo\":%zu,\"little_endian\":%s,\"linux_clock\":%s}\n", ICMPV6_TRACE_LEVEL, IPV6_SUPPORT, sizeof(size_t), sizeof(Icmpv6Header), sizeof(Icmpv6EchoMessage), *(uint8_t *)&endian ? "true" : "false",
#ifdef __linux__
 "true"
#else
 "false"
#endif
 );
 return 0;
}
