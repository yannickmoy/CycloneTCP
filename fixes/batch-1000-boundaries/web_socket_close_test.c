#include <stdio.h>
#include <stdlib.h>
#include "core/net.h"
#include "web_socket/web_socket.h"
#include "web_socket/web_socket_frame.h"
#include "web_socket/web_socket_transport.h"
/* A server receives a masked close frame announcing 4000 bytes; the application calls webSocketReceive until it is told the connection is gone. */
static uint8_t in[6000] = {0x88, 0xFE, 0x0F, 0xA0, 1, 2, 3, 4}; static size_t pos;
error_t webSocketReceiveData(WebSocket *w, void *d, size_t s, size_t *r, uint_t f) { memcpy(d, in + pos, s); pos += s; *r = s; return NO_ERROR; }
int main(void)
{
   WebSocket *w = calloc(1, sizeof(*w)); uint8_t d[64]; size_t n; WebSocketFrameType t; int i; error_t e; w->state = WS_STATE_OPEN; w->endpoint = WS_ENDPOINT_SERVER; w->rxContext.fin = TRUE; w->statusCode = WS_STATUS_CODE_NO_STATUS_RCVD;
   for(i = 1; i <= 3; i++) { t = 0; e = webSocketReceive(w, d, sizeof(d), &t, &n); printf("call %d -> error %d\n", i, e); fflush(stdout); }
   return 0;
}
