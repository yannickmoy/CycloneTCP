#define _DEFAULT_SOURCE 1
#include <unistd.h>
#include "core/net.h"
#include "core/udp.h"
#include "core/ethernet.h"
#include "ppp/ppp.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
static unsigned calls, allocated, released, checks, rejects;
static int active;
void *__real_osAllocMem(size_t n);
void *__wrap_osAllocMem(size_t n)
{
   void *p = __real_osAllocMem(n);
   if(active) { calls++; if(p) allocated++; }
   return p;
}
void __real_osFreeMem(void *p);
void __wrap_osFreeMem(void *p)
{
   if(active) released++;
   __real_osFreeMem(p);
}
_Static_assert(__builtin_types_compatible_p(__typeof__(&osAllocMem), __typeof__(&__wrap_osAllocMem)), "allocation observer type");
_Static_assert(__builtin_types_compatible_p(__typeof__(&osFreeMem), __typeof__(&__wrap_osFreeMem)), "free observer type");
typedef NetBuffer *(*Allocator)(size_t, size_t *);
static size_t link_size(void)
{
#if ETH_SUPPORT == ENABLED
   size_t n = sizeof(EthHeader);
#if ETH_VLAN_SUPPORT == ENABLED
   n += sizeof(VlanTag);
#endif
#if ETH_VMAN_SUPPORT == ENABLED
   n += sizeof(VlanTag);
#endif
#if ETH_PORT_TAGGING_SUPPORT == ENABLED
   n += ETH_PORT_TAG_SIZE;
#endif
   return n;
#elif PPP_SUPPORT == ENABLED
   return PPP_FRAME_HEADER_SIZE;
#else
   return 0;
#endif
}
static size_t ip_size(void)
{
#if IPV6_SUPPORT == ENABLED
   return sizeof(Ipv6Header) + sizeof(Ipv6FragmentHeader);
#else
   return sizeof(Ipv4Header) + sizeof(Ipv4RouterAlertOption);
#endif
}
static size_t capacity(void)
{
#if IPV4_SUPPORT == ENABLED && IPV6_SUPPORT == ENABLED
   size_t n = N(MAX(IPV4_MAX_FRAG_DATAGRAM_SIZE, IPV6_MAX_FRAG_DATAGRAM_SIZE)) + 3;
#elif IPV4_SUPPORT == ENABLED
   size_t n = N(IPV4_MAX_FRAG_DATAGRAM_SIZE) + 3;
#else
   size_t n = N(IPV6_MAX_FRAG_DATAGRAM_SIZE) + 3;
#endif
   return n * NET_MEM_POOL_BUFFER_SIZE - sizeof(NetBuffer) - n * sizeof(ChunkDesc);
}
static void one(Allocator f, unsigned layer, size_t overhead, size_t n)
{
   struct {size_t a, offset, b;} guarded = {77, 12345, 99};
   NetBuffer *b;
   int overflow = n > SIZE_MAX - overhead;
   int success;
   calls = allocated = released = 0;
   active = 1;
   b = f(n, &guarded.offset);
   success = (b != NULL);
   if(overflow)
   {
      assert(b == NULL);
      assert(calls == 0);
      rejects++;
   }
   else if(n + overhead <= capacity())
   {
      uint8_t *last;
      assert(b != NULL && guarded.offset == overhead);
      assert(netBufferGetLength(b) == n + overhead);
      last = netBufferAt(b, n + overhead - 1, 1);
      assert(last); *last = 0xa5;
      netBufferFree(b);
   }
   else
   {
      assert(b == NULL);
   }
   if(!success)
   {
#if ETH_SUPPORT == DISABLED && PPP_SUPPORT == DISABLED
      //UDP's newly rejected own-header addition never calls IP or touches offset
      assert(guarded.offset == ((layer == 0 && n > SIZE_MAX - sizeof(UdpHeader)) ? 12345 : 0));
#else
      assert(guarded.offset == 12345);
      (void)layer;
#endif
   }
   assert(guarded.a == 77 && guarded.b == 99);
   assert(allocated == released);
   active = 0;
   checks++;
}
static void layer(Allocator f, unsigned id, size_t overhead)
{
   size_t i;
   size_t lengths[] = {0, 1, 7, 8, 512, capacity()-overhead,
      capacity()-overhead+1, 65536, SIZE_MAX-overhead, SIZE_MAX-overhead+1, SIZE_MAX};
   for(i=0;i<sizeof(lengths)/sizeof(lengths[0]);i++) one(f,id,overhead,lengths[i]);
   for(i=0;i<256;i++) one(f,id,overhead,SIZE_MAX-i);
}
static NetBuffer *retained[32768];
static void limited(void)
{
   struct rlimit lim = {33554432,33554432};
   unsigned n, k; size_t o; NetBuffer *b;
   assert(setrlimit(RLIMIT_AS,&lim)==0);
   for(n=0;n<32768;n++) {retained[n]=udpAllocBuffer(0,&o);if(!retained[n])break;}
   assert(n>0&&n<32768);o=12345;calls=allocated=released=0;active=1;
   b=udpAllocBuffer(0,&o);assert(b==NULL&&calls==1&&allocated==0&&released==0);
#if ETH_SUPPORT == DISABLED && PPP_SUPPORT == DISABLED
   assert(o==0);
#else
   assert(o==12345);assert(udpAllocBuffer(0,NULL)==NULL);
#endif
   active=0;
   for(k=0;k<n;k++)netBufferFree(retained[k]);
   printf("LIMIT=33554432 RETAINED=%u OFFSET=%zu\n",n,o);
}
int main(int argc,char **argv)
{
   unsigned mode = argc>1 ? (unsigned)strtoul(argv[1],NULL,10) : 0;
   if(mode==100) {limited();return 0;}
   if(mode==1) {one(udpAllocBuffer,0,sizeof(UdpHeader)+ip_size()+link_size(),SIZE_MAX);return 0;}
   layer(udpAllocBuffer,0,sizeof(UdpHeader)+ip_size()+link_size());
   layer(ipAllocBuffer,1,ip_size()+link_size());
#if ETH_SUPPORT == ENABLED
   layer(ethAllocBuffer,2,link_size());
#elif PPP_SUPPORT == ENABLED
   layer(pppAllocBuffer,2,link_size());
#endif
   //New overflow paths with unused offset storage and no allocation
   assert(udpAllocBuffer(SIZE_MAX,NULL)==NULL);
#if ETH_SUPPORT == ENABLED || PPP_SUPPORT == ENABLED
   assert(ipAllocBuffer(SIZE_MAX,NULL)==NULL);
#endif
   printf("CHECKS=%u OVERFLOW_REJECTIONS=%u OFFSET=%zu CAPACITY=%zu\n",checks,rejects,sizeof(UdpHeader)+ip_size()+link_size(),capacity());
   return 0;
}
