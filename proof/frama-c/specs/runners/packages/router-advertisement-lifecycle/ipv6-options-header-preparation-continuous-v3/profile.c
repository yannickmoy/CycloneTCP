#include "core/net.h"
#include <stdio.h>
int main(void)
{
   const uint16_t endianProbe = 1;
   printf("{\"IPV6_TRACE_LEVEL\":%d,\"IPV6_SUPPORT\":%d,\"hop\":%zu,\"dest\":%zu,\"router_alert\":%zu,\"option\":%zu,\"net_buffer\":%zu,\"chunk_desc\":%zu,\"size_t\":%zu,\"chunk_count\":%zu,\"chunk_length\":%zu,\"little_endian\":%s}\n",
      IPV6_TRACE_LEVEL, IPV6_SUPPORT, sizeof(Ipv6HopByHopOptHeader),
      sizeof(Ipv6DestOptHeader), sizeof(Ipv6RouterAlertOption), sizeof(Ipv6Option),
      sizeof(NetBuffer), sizeof(ChunkDesc), sizeof(size_t),
      sizeof(((NetBuffer *)0)->chunkCount), sizeof(((ChunkDesc *)0)->length),
      ((const unsigned char *)&endianProbe)[0] == 1 ? "true" : "false");
   return 0;
}
