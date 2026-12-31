#include "core/net.h"
#include <stdio.h>
int main(void) {
 const uint16_t endian_probe=1;
 const char *little_endian=((const unsigned char *)&endian_probe)[0]==1 ? "true" : "false";
#ifdef _CPU_BIG_ENDIAN
 const char *big_macro="true";
#else
 const char *big_macro="false";
#endif
#if defined(__linux__)
 const char *linux_profile="true";
#else
 const char *linux_profile="false";
#endif
 printf("{\"IPV6_TRACE_LEVEL\":%d,\"IPV6_SUPPORT\":%d,\"sizeof_ipv6_header\":%zu,\"sizeof_ipv6_addr\":%zu,\"sizeof_size_t\":%zu,\"linux_clock\":%s,\"little_endian\":%s,\"cpu_big_endian_macro\":%s}\n", IPV6_TRACE_LEVEL, IPV6_SUPPORT, sizeof(Ipv6Header), sizeof(Ipv6Addr), sizeof(size_t), linux_profile, little_endian, big_macro);
 return 0;
}
