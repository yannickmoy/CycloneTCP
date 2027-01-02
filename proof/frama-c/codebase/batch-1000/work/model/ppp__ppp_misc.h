#include "trace.h"
#include "core/net.h"
#include "core/net_mem.h"
#include "ppp/ppp.h"
#include "ppp/ppp_misc.h"
#include "ppp/ppp_debug.h"
#include "ppp/lcp.h"
#include "ppp/ipcp.h"
#include "ppp/ipv6cp.h"
#include "endian16.h"
#include "netbuf_wp.h"
#ifdef PROOF_WP
/*@ NB_ALLOC(*offset == PPP_FRAME_HEADER_SIZE) */
NetBuffer *pppAllocBuffer(size_t length, size_t *offset);
/*@ requires buffer == (NetBuffer *)&nbCell; terminates \true; exits \false; assigns nbCell \from nbCell; assigns \result \from indirect:nbCell; */
error_t pppSendFrame(NetInterface *interface, NetBuffer *buffer, size_t offset, uint16_t protocol);
#endif
/* Option lists, as checked by lcp/ipcp/ipv6cpProcessConfigureReq before any reply: each length is at least 2 and stays inside the list. */
/*@ axiomatic PppOptions {
      predicate optList{L}(uint8_t *p, integer n) reads p[0 .. n - 1];
      axiom optStep{L}: \forall uint8_t *p, integer n; optList(p, n) && n > 0 ==> n >= 2 && 2 <= p[1] <= n && optList(p + p[1], n - p[1]);
      predicate answered{L}(uint8_t *out, integer n) reads out[0 .. n - 1]; // the reply already holds the authentication option of the local settings
    } */
#ifdef PROOF_WP
/* Option parsers. Each adds to the reply at most one option, no longer than the one received, except that the first
   authentication option of a Nak may be one byte longer (PAP answered by CHAP); see lcpAddAuthProtocolOption. */
/*@ requires \valid(context) && inPacketLen >= 2 && \valid_read((uint8_t *)option + (0 .. inPacketLen - 1)) && \initialized((uint8_t *)option + (0 .. inPacketLen - 1)) && 2 <= option->length <= inPacketLen;
    requires \initialized((uint8_t *)outPacket + (0 .. 3)) && 4 <= outPacket->length;
    requires room: \valid((uint8_t *)outPacket + (0 .. outPacket->length + option->length - 1 + (answered((uint8_t *)outPacket, outPacket->length) ? 0 : 1)));
    terminates \true; exits \false; assigns context->peerConfig, outPacket->length, ((uint8_t *)outPacket)[outPacket->length .. outPacket->length + option->length];
    ensures \initialized(&outPacket->length) && \initialized(&context->peerConfig) && \old(outPacket->length) <= outPacket->length;
    ensures outPacket->length <= \old(outPacket->length) + option->length + (\old(answered((uint8_t *)outPacket, outPacket->length)) ? 0 : 1);
    ensures \old(answered((uint8_t *)outPacket, outPacket->length)) || outPacket->length > \old(outPacket->length) + option->length ==> answered((uint8_t *)outPacket, outPacket->length); */
error_t lcpParseOption(PppContext *context, PppOption *option, size_t inPacketLen, PppConfigurePacket *outPacket);
/*@ requires \valid(context) && inPacketLen >= 2 && \valid_read((uint8_t *)option + (0 .. inPacketLen - 1)) && \initialized((uint8_t *)option + (0 .. inPacketLen - 1)) && 2 <= option->length <= inPacketLen;
    requires \initialized((uint8_t *)outPacket + (0 .. 3)) && 4 <= outPacket->length && \valid((uint8_t *)outPacket + (0 .. outPacket->length + option->length - 1));
    terminates \true; exits \false; assigns context->peerConfig, outPacket->length, ((uint8_t *)outPacket)[outPacket->length .. outPacket->length + option->length - 1];
    ensures \initialized(&outPacket->length) && \old(outPacket->length) <= outPacket->length <= \old(outPacket->length) + option->length; */
error_t ipcpParseOption(PppContext *context, PppOption *option, size_t inPacketLen, PppConfigurePacket *outPacket);
/*@ requires \valid(context) && inPacketLen >= 2 && \valid_read((uint8_t *)option + (0 .. inPacketLen - 1)) && \initialized((uint8_t *)option + (0 .. inPacketLen - 1)) && 2 <= option->length <= inPacketLen;
    requires \initialized((uint8_t *)outPacket + (0 .. 3)) && 4 <= outPacket->length && \valid((uint8_t *)outPacket + (0 .. outPacket->length + option->length - 1));
    terminates \true; exits \false; assigns context->peerConfig, outPacket->length, ((uint8_t *)outPacket)[outPacket->length .. outPacket->length + option->length - 1];
    ensures \initialized(&outPacket->length) && \old(outPacket->length) <= outPacket->length <= \old(outPacket->length) + option->length; */
error_t ipv6cpParseOption(PppContext *context, PppOption *option, size_t inPacketLen, PppConfigurePacket *outPacket);
#endif
