/* TCP sockets in every state the stack can reach: all numeric fields arbitrary, except the invariants written in numbers(); queues of 0 to 3 items.
   Each helper of tcp_misc.c may change any numeric field of the socket, may empty or shorten its queues, and returns any result. */
#include <__fc_builtin.h>
#include <stddef.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "core/tcp.h"
#include "core/tcp_fsm.h"
#include "core/tcp_misc.h"
#include "core/tcp_timer.h"
#include "core/socket.h"
#include "core/ip.h"
#include "ipv4/ipv4_misc.h"
#include "date_time.h"
static NetContext net; static NetInterface nif, nif2; static TcpSynQueueItem syn[4]; static TcpQueueItem rtx[2]; static OsEvent userEvt;
#define NDET Frama_C_interval(0, 1)
/* One pass per queue length 0..3 and per allocation outcome: a segment or timer only touches the queue of one socket, so all sockets use the same length. */
static int qLen, poolFail;
static void queues(Socket *s) { s->synQueue = qLen ? &syn[qLen - 1] : NULL; s->retransmitQueue = NDET ? NULL : NDET ? &rtx[0] : &rtx[1]; }
static void items(void)
{
   int i; Frama_C_make_unknown((char *) syn, sizeof(syn)); Frama_C_make_unknown((char *) rtx, sizeof(rtx));
   //@ loop unroll 4;
   for(i = 0; i < 4; i++) { syn[i].next = (i == 0 || i == 3) ? NULL : &syn[i - 1]; syn[i].interface = &nif; }
   rtx[0].next = NULL; rtx[1].next = &rtx[0];
}
static void numbers(Socket *s)
{
   /* field by field range, so that the pointers keep their values even when s may be any socket of the table */
#define RANGE(from, to) Frama_C_make_unknown((char *) &s->from, offsetof(Socket, to) - offsetof(Socket, from));
   RANGE(localIpAddr, userEvent) RANGE(state, retransmitQueue) RANGE(retransmitTimer, synQueue) RANGE(synQueueSize, receiveQueue)
   s->userEvent = NDET ? NULL : &userEvt; s->smss = Frama_C_interval(1, 65535); /* at least TCP_MIN_MSS after SYN processing, and never 0 */
#if (TCP_WINDOW_SCALE_SUPPORT == ENABLED)
   s->sndWndShift = Frama_C_interval(0, 14);
#endif
}
static void sockets(void)
{
   int i;
   items();
   //@ loop unroll 64;
   for(i = 0; i < SOCKET_MAX_COUNT; i++) { Socket *s = &net.socketTable[i]; s->descriptor = i; s->type = Frama_C_interval(0, 7); s->netContext = &net; s->interface = NDET ? NULL : NDET ? &nif : &nif2; queues(s); numbers(s); s->receiveQueue = NULL; }
}
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 400))
#define CHANGE(s) { numbers(s); queues(s); }
error_t tcpRetransmitSegment(Socket *socket) { numbers(socket); return ANYERR; }
error_t tcpSendResetSegment(Socket *socket, uint32_t seqNum) { return ANYERR; }
error_t tcpSendSegment(Socket *socket, uint8_t flags, uint32_t seqNum, uint32_t ackNum, size_t length, bool_t addToQueue) { /* sends socket data; leaves sndUser, sndNxt, sndUna and smss to its caller */ socket->rcvWnd = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF); return ANYERR; }
void tcpUpdateEvents(Socket *socket) { socket->eventFlags = Frama_C_interval(0, 0xFFFF); }
void tcpChangeState(Socket *socket, TcpState newState) { socket->state = newState; tcpUpdateEvents(socket); }
void tcpDeleteControlBlock(Socket *socket) { CHANGE(socket) socket->synQueue = NULL; socket->retransmitQueue = NULL; }
error_t tcpCheckAck(Socket *socket, const TcpHeader *segment, size_t length) { uint8_t f = segment->flags; CHANGE(socket) return ANYERR; }
error_t tcpCheckSeqNum(Socket *socket, const TcpHeader *segment, size_t length) { uint32_t n = segment->seqNum; return ANYERR; }
error_t tcpCheckSyn(Socket *socket, const TcpHeader *segment, size_t length) { uint8_t f = segment->flags; return ANYERR; }
bool_t tcpComputeRto(Socket *socket) { numbers(socket); return NDET; }
bool_t tcpIsDuplicateSyn(Socket *socket, const IpPseudoHeader *pseudoHeader, const TcpHeader *segment) { uint16_t p = segment->srcPort; return NDET; }
error_t tcpNagleAlgo(Socket *socket, uint_t flags) { CHANGE(socket) return ANYERR; }
void tcpProcessSegmentData(Socket *socket, const TcpHeader *segment, const NetBuffer *buffer, size_t offset, size_t length) { uint32_t n = segment->seqNum; CHANGE(socket) }
error_t tcpRejectSegment(NetInterface *interface, const IpPseudoHeader *pseudoHeader, const TcpHeader *segment, size_t length) { uint32_t n = segment->seqNum; return ANYERR; }
void tcpStartPersistTimer(Socket *socket) { socket->wndProbeCount = 0; }
void tcpUpdateRetransmitQueue(Socket *socket) { CHANGE(socket) }
void tcpDumpHeader(const TcpHeader *segment, size_t length, uint32_t iss, uint32_t irs) { }
/* An option found by tcpGetOption lies inside the header with at least 2 bytes; its storage ends at its announced length. */
/* One pass each: the option has the length its kind requires, a shorter one, a longer one. */
static int optMode;
const TcpOption *tcpGetOption(const TcpHeader *segment, uint8_t kind)
{
   static uint8_t o[40]; int e = kind == TCP_OPTION_MAX_SEGMENT_SIZE ? 4 : kind == TCP_OPTION_WINDOW_SCALE_FACTOR ? 3 : 2;
   if(NDET || (optMode == 1 && e == 2)) return NULL;
   Frama_C_make_unknown((char *) o, 40);
   if(optMode == 0) { o[40 - e] = kind; o[41 - e] = e; return (TcpOption *) (o + 40 - e); }
   o[0] = kind; o[1] = optMode == 1 ? Frama_C_interval(2, e - 1) : Frama_C_interval(e + 1, 40); return (TcpOption *) o;
}
/*@ requires \valid(timer); terminates \true; exits \false; assigns *timer \from interval; ensures \initialized(timer); */ void netStartTimer(NetTimer *timer, systime_t interval);
/*@ requires \valid(timer); terminates \true; exits \false; assigns *timer \from \nothing; ensures \initialized(timer); */ void netStopTimer(NetTimer *timer);
/*@ requires \valid(timer) && \initialized(timer); terminates \true; exits \false; assigns \result \from *timer; */ bool_t netTimerExpired(NetTimer *timer);
/*@ terminates \true; exits \false; assigns \result \from \nothing; */ uint16_t ipCalcUpperLayerChecksumEx(const void *pseudoHeader, size_t pseudoHeaderLen, const NetBuffer *buffer, size_t offset, size_t length);
/*@ terminates \true; exits \false; assigns \result \from ipAddr; */ bool_t ipv4IsBroadcastAddr(NetInterface *interface, Ipv4Addr ipAddr);
static char_t timeText[16]; const char_t *formatSystemTime(systime_t time, char_t *str) { return timeText; }
void *memPoolAlloc(size_t size) { if(poolFail) return NULL; syn[3].next = NULL; Frama_C_make_unknown((char *) &syn[3], sizeof(syn[3])); return &syn[3]; }
/*@ terminates \true; exits \false; assigns \nothing; */ void memPoolFree(void *p);
