#include "core/net.h"
#include <stdio.h>
int main(void) {
 const uint16_t endian_probe=1;
#ifdef _CPU_BIG_ENDIAN
 const char *big_macro="true";
#else
 const char *big_macro="false";
#endif
 printf("{\"IPV6_TRACE_LEVEL\":%d,\"IPV6_SUPPORT\":%d,\"hop_header\":%zu,\"router_alert\":%zu,\"option\":%zu,\"fragment_header\":%zu,\"net_buffer\":%zu,\"chunk_desc\":%zu,\"size_t\":%zu,\"chunk_count\":%zu,\"chunk_length\":%zu,\"little_endian\":%s,\"cpu_big_endian_macro\":%s}\n", IPV6_TRACE_LEVEL,IPV6_SUPPORT,sizeof(Ipv6HopByHopOptHeader),sizeof(Ipv6RouterAlertOption),sizeof(Ipv6Option),sizeof(Ipv6FragmentHeader),sizeof(NetBuffer),sizeof(ChunkDesc),sizeof(size_t),sizeof(((NetBuffer *)0)->chunkCount),sizeof(((ChunkDesc *)0)->length),((const unsigned char *)&endian_probe)[0]==1 ? "true":"false",big_macro);
 return 0;
}
