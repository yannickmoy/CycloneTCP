#include "ipv6/ipv6_multicast.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 Ipv6FilterEntry entry;
 switch(Frama_C_interval(0,1)) {
 case 0:
  ipv6DeleteMulticastFilterEntry(&entry);
  /*@ assert zero_address: \forall integer k; 0 <= k < 16 ==> entry.addr.b[k] == 0; */
  /*@ assert address_initialized: \initialized(entry.addr.b + (0 .. 15)); */
  /*@ assert refcount_unwritten: !\initialized(&entry.anySourceRefCount); */
  /*@ assert source_count_unwritten: !\initialized(&entry.srcFilter.numSources); */
#if (IPV6_MAX_MULTICAST_SOURCES > 0)
  /*@ assert sources_unwritten: !\initialized(&entry.srcFilter.sources[0].b[0]); */
#endif
  break;
 case 1: {
  uint_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  entry.anySourceRefCount=saved;
  entry.addr.b[0]=Frama_C_interval(0,255);
  entry.addr.b[1]=Frama_C_interval(0,255);
  entry.addr.b[2]=Frama_C_interval(0,255);
  entry.addr.b[3]=Frama_C_interval(0,255);
  entry.addr.b[4]=Frama_C_interval(0,255);
  entry.addr.b[5]=Frama_C_interval(0,255);
  entry.addr.b[6]=Frama_C_interval(0,255);
  entry.addr.b[7]=Frama_C_interval(0,255);
  entry.addr.b[8]=Frama_C_interval(0,255);
  entry.addr.b[9]=Frama_C_interval(0,255);
  entry.addr.b[10]=Frama_C_interval(0,255);
  entry.addr.b[11]=Frama_C_interval(0,255);
  entry.addr.b[12]=Frama_C_interval(0,255);
  entry.addr.b[13]=Frama_C_interval(0,255);
  entry.addr.b[14]=Frama_C_interval(0,255);
  entry.addr.b[15]=Frama_C_interval(0,255);
  ipv6DeleteMulticastFilterEntry(&entry);
  /*@ assert arbitrary_address_cleared: \forall integer k; 0 <= k < 16 ==> entry.addr.b[k] == 0; */
  /*@ assert arbitrary_address_initialized: \initialized(entry.addr.b + (0 .. 15)); */
  /*@ assert refcount_preserved: entry.anySourceRefCount == saved; */
  /*@ assert other_metadata_unwritten: !\initialized(&entry.macFilterConfigured); */
  break;
 }
 }
}
