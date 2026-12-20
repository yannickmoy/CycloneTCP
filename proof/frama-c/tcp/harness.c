/* SPDX-License-Identifier: GPL-2.0-or-later
 * Analysis entry points only; no replacement TCP implementations.
 * Frama-C interval functions denote every value in the indicated range.
 */
#include "core/net.h"
#include "core/tcp_misc.h"
#include <stdlib.h>
#include <__fc_builtin.h>

_Static_assert(sizeof(TcpHeader) == 20, "TCP header layout");
#ifndef __FRAMAC__
_Static_assert(_Alignof(TcpHeader) == 1, "packed TCP header");
#endif
_Static_assert(offsetof(TcpHeader, options) == 20, "TCP options offset");
_Static_assert(sizeof(TcpOption) == 2, "TCP option layout");
_Static_assert(_Alignof(TcpOption) == 1, "packed TCP option");
_Static_assert(sizeof(TcpSackBlock) == 8, "SACK block layout");
_Static_assert(TCP_MAX_HEADER_LENGTH == 60, "proof configuration");
_Static_assert(TCP_MAX_SACK_BLOCKS == 4, "proof configuration");

void proofGetOption(void)
{
   uint8_t offset = Frama_C_interval_split(0, 15);
   size_t capacity = offset >= 5 ? offset * 4 : sizeof(TcpHeader);
   TcpHeader *segment = malloc(capacity);
   if(segment == NULL) return;
   Frama_C_make_unknown((char *)segment, capacity);
   segment->dataOffset = offset;
   uint8_t kind = Frama_C_interval(0, 255);
   tcpGetOption(segment, kind);
   free(segment);
}

void proofAddOption(void)
{
   uint8_t offset = Frama_C_interval_split(5, 15);
   uint8_t length = Frama_C_interval_split(0, 255);
   uint8_t kind = Frama_C_interval(0, 255);
   TcpHeader *segment = malloc(TCP_MAX_HEADER_LENGTH);
   uint8_t *value = NULL;
   if(segment == NULL) return;
   Frama_C_make_unknown((char *)segment, TCP_MAX_HEADER_LENGTH);
   segment->dataOffset = offset;
   if(length > 0 && offset * 4 + length + sizeof(TcpOption) <= TCP_MAX_HEADER_LENGTH)
   {
      value = malloc(length);
      if(value == NULL)
      {
         free(segment);
         return;
      }
      Frama_C_make_unknown((char *)value, length);
   }
   tcpAddOption(segment, kind, value, length);
   free(value);
   free(segment);
}

void proofSack(void)
{
   /* Only the fields read by tcpUpdateSackBlocks are made arbitrary. */
   Socket socket = {0};
   uint32_t leftEdge = Frama_C_unsigned_int_interval(0, UINT32_MAX);
   uint32_t rightEdge = Frama_C_unsigned_int_interval(0, UINT32_MAX);
   socket.rcvNxt = Frama_C_unsigned_int_interval(0, UINT32_MAX);
   Frama_C_make_unknown((char *)socket.sackBlock, sizeof(socket.sackBlock));
   socket.sackBlockCount = Frama_C_interval_split(0, TCP_MAX_SACK_BLOCKS);
   tcpUpdateSackBlocks(&socket, &leftEdge, &rightEdge);
}
