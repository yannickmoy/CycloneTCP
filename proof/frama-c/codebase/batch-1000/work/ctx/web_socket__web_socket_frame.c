// LINK: ../Common/cpu_endian.c
/* A frame as webSocketReceiveEx leaves it: in the receive buffer, complete header, and for a close frame of at most 125 bytes its payload. Every opcode, flag and length. */
#include <__fc_builtin.h>
#include "core/net.h"
#include "web_socket/web_socket.h"
#include "web_socket/web_socket_frame.h"
#include "web_socket/web_socket_misc.h"
#define NDET Frama_C_interval(0, 1)
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 600))
#define UNK(x) Frama_C_make_unknown((char *) &x, sizeof(x))
WebSocketRandCallback webSockRandCallback; static WebSocket ws;
static error_t rnd(uint8_t *data, size_t length) { Frama_C_make_unknown((char *) data, length); return ANYERR; }
bool_t webSocketCheckStatusCode(uint16_t statusCode) { return NDET; }
bool_t webSocketCheckUtf8Stream(WebSocketUtf8Context *context, const uint8_t *data, size_t length, size_t remaining) { uint8_t a = data[0], b = data[length - 1]; UNK(*context); return NDET; }
static void any(void) { ws.endpoint = NDET ? WS_ENDPOINT_CLIENT : WS_ENDPOINT_SERVER; ws.statusCode = Frama_C_interval(0, 65535); UNK(ws.txContext); UNK(ws.rxContext); UNK(ws.utf8Context); webSockRandCallback = NULL; if(NDET) webSockRandCallback = rnd; }
void eva_main(void)
{
   int op, len, mask; WebSocketFrameType t; WebSocketFrame *f = (WebSocketFrame *) ws.rxContext.buffer; size_t n;
   any(); webSocketFormatFrameHeader(&ws, NDET, Frama_C_interval(0, 15), Frama_C_interval(0, 125)); any(); webSocketFormatFrameHeader(&ws, NDET, Frama_C_interval(0, 15), Frama_C_interval(126, 65535)); any(); webSocketFormatFrameHeader(&ws, NDET, Frama_C_interval(0, 15), Frama_C_unsigned_long_interval(65536, 0xFFFFFFFFFFFFFFFF));
   any(); webSocketFormatCloseFrame(&ws);
   //@ loop unroll 16;
   for(op = 0; op < 16; op++)
   //@ loop unroll 2;
   for(mask = 0; mask < 2; mask++)
   //@ loop unroll 128;
   for(len = 0; len < 128; len++)
   {
      if(op != WS_FRAME_TYPE_CLOSE && len > 3 && len < 125) continue;
      any(); f->opcode = op; f->mask = mask; f->payloadLen = len; f->fin = NDET; f->reserved = Frama_C_interval(0, 7); t = Frama_C_interval(0, 15);
      webSocketParseFrameHeader(&ws, f, NDET ? NULL : &t);
   }
}
