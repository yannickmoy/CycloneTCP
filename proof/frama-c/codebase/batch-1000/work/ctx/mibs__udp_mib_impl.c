// EVAX: -eva-split-return auto
/* The SNMP agent's calls on the real object table udpMibModule: any instance suffix, any socket and UDP callback tables; outputs end exactly at the announced size. */
// LINK: mibs/udp_mib_module.c mibs/mib_common.c core/ip.c ../CycloneCRYPTO/encoding/oid.c ../Common/cpu_endian.c
#include <__fc_builtin.h>
#include "core/net.h"
#include "core/udp.h"
#include "mibs/mib_common.h"
#include "encoding/asn1.h"
#include "mibs/udp_mib_impl.h"
#include "mibs/udp_mib_module.h"
#include "@WORK@/ctx/strcmp.h"
static NetContext net; static uint8_t key[MIB_MAX_OID_SIZE], out[MIB_MAX_OID_SIZE]; static void proofCallback(NetInterface *interface,    const IpPseudoHeader *pseudoHeader, const UdpHeader *header,    const NetBuffer *buffer, size_t offset, const NetRxAncillary *ancillary,    void *param) { }
NetContext *netGetDefaultContext(void) { return &net; }
static void addr(IpAddr *a) { Frama_C_make_unknown((char *) a, sizeof(*a)); a->length = Frama_C_interval(0, 1) ? 0 : Frama_C_interval(0, 1) ? sizeof(Ipv4Addr) : sizeof(Ipv6Addr); }
static void tables(void)
{
   int i;
   //@ loop unroll 64;
   for(i = 0; i < SOCKET_MAX_COUNT; i++) { net.socketTable[i].type = Frama_C_interval(0, 7); net.socketTable[i].localPort = Frama_C_interval(0, 65535); net.socketTable[i].remotePort = Frama_C_interval(0, 65535); addr(&net.socketTable[i].localIpAddr); addr(&net.socketTable[i].remoteIpAddr); }
   //@ loop unroll 64;
   for(i = 0; i < UDP_CALLBACK_TABLE_SIZE; i++) { net.udpCallbackTable[i].port = Frama_C_interval(0, 65535); net.udpCallbackTable[i].callback = Frama_C_interval(0, 1) ? proofCallback : NULL; }
}
void eva_main(void)
{
   int i, k; udpMibInit();
   //@ loop unroll 200;
   for(i = 0; i < udpMibModule.numObjects; i++)
   {
      const MibObject *o = &udpMibModule.objects[i]; size_t n = Frama_C_interval(o->oidLen, MIB_MAX_OID_SIZE), m;
      if(!(o->getNext == udpMibGetNextUdpEndpointEntry)) continue;
      tables(); Frama_C_make_unknown((char *) key, sizeof(key)); Frama_C_make_unknown((char *) out, sizeof(out));
      m = 4; o->getValue(o, key, n, (MibVariant *) (out + sizeof(out) - 4), &m);
      //@ loop unroll 200;
      for(k = 0; k <= MIB_MAX_OID_SIZE; k++) { m = k; o->getNext(o, key, n, out + sizeof(out) - k, &m); }
   }
}
