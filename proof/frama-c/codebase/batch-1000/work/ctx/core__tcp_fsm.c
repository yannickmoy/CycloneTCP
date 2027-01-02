// EVAX: -eva-interprocedural-splits -eva-slevel-function tcpStateListen:200
// LINK: ../Common/cpu_endian.c
#include "@WORK@/ctx/tcp.h"
#include "@WORK@/ctx/netbuf.h"
static union { IpPseudoHeader p; uint8_t raw[64]; } ph; static NetRxAncillary anc; static uint32_t segMem[15]; 
static void header(int v6) { Frama_C_make_unknown((char *) &ph, sizeof(ph)); ph.p.length = v6 ? sizeof(Ipv6PseudoHeader) : sizeof(Ipv4PseudoHeader); }
static TcpHeader *seg(void) { Frama_C_make_unknown((char *) segMem, sizeof(segMem)); return (TcpHeader *) segMem; }
static void idle(void) { int i; //@ loop unroll 16;
   for(i = 0; i < SOCKET_MAX_COUNT; i++) net.socketTable[i].type = SOCKET_TYPE_UNUSED; }
static void notListening(void) { int i; //@ loop unroll 16;
   for(i = 0; i < SOCKET_MAX_COUNT; i++) { net.socketTable[i].state = Frama_C_interval(TCP_STATE_LISTEN + 1, 20); if(NDET) net.socketTable[i].state = Frama_C_interval(0, TCP_STATE_LISTEN - 1); } }
#define S sockets(); t = seg(); Frama_C_make_unknown((char *) nbMem, sizeof(nbMem)); b = nbNew(100, 0, &o);
void eva_main(void)
{
   size_t n, o, len = Frama_C_interval(0, 65495); int v6, full, i; NetBuffer *b; TcpHeader *t; Socket *s = &net.socketTable[1]; nif.netContext = &net; nif2.netContext = &net; Frama_C_make_unknown((char *) &anc, sizeof(anc));
   /* Listening sockets: every queue length, full or not, pool empty or not, and every option length class. */
   //@ loop unroll 4;
   for(qLen = 0; qLen < 4; qLen++)
   //@ loop unroll 2;
   for(poolFail = 0; poolFail < 2; poolFail++)
   //@ loop unroll 2;
   for(full = 0; full < 2; full++)
   //@ loop unroll 3;
   for(optMode = 0; optMode < 3; optMode++)
   //@ loop unroll 2;
   for(v6 = 0; v6 < 2; v6++)
   {
      header(v6); S s->synQueueSize = full ? Frama_C_interval(0, qLen) : Frama_C_unsigned_int_interval(qLen + 1, 0xFFFFFFFF); tcpStateListen(s, &nif, &ph.p, t, len);
      /* through tcpProcessSegment: the first matching listener is used and the others are not touched, so one listener at each table index */
      if(optMode == 0) { //@ loop unroll 16;
         for(i = 0; i < SOCKET_MAX_COUNT; i++) { idle(); s = &net.socketTable[i]; items(); queues(s); numbers(s); s->type = SOCKET_TYPE_STREAM; s->state = TCP_STATE_LISTEN; s->synQueueSize = full ? Frama_C_interval(0, qLen) : Frama_C_unsigned_int_interval(qLen + 1, 0xFFFFFFFF); b = nbNew(60, 0, &o); tcpProcessSegment(&nif, &ph.p, b, 0, &anc); } s = &net.socketTable[1]; }
   }
   /* Every other state, any table. */
   qLen = 1; poolFail = 0;
   //@ loop unroll 3;
   for(optMode = 0; optMode < 3; optMode++)
   //@ loop unroll 2;
   for(v6 = 0; v6 < 2; v6++)
   {
      header(v6); S tcpStateClosed(&nif, &ph.p, t, len); S tcpStateSynSent(s, t, len);
      //@ loop unroll 80;
      for(n = 19; n <= 60; n += (n % 4 == 3 ? 1 : 3)) { sockets(); notListening(); b = nbNew(n, 0, &o); tcpProcessSegment(&nif, &ph.p, b, 0, &anc); }
   }
   qLen = 1; poolFail = 0; Frama_C_make_unknown((char *) &ph, sizeof(ph)); ph.p.length = 1; sockets(); notListening(); b = nbNew(40, 0, &o); tcpProcessSegment(&nif, &ph.p, b, 0, &anc);
   optMode = 0; S tcpStateSynReceived(s, t, b, 20, len); S tcpStateEstablished(s, t, b, 20, len); S tcpStateCloseWait(s, t, len); S tcpStateLastAck(s, t, len);
   S tcpStateFinWait1(s, t, b, 20, len); S tcpStateFinWait2(s, t, b, 20, len); S tcpStateClosing(s, t, len); S tcpStateTimeWait(s, t, len);
}
