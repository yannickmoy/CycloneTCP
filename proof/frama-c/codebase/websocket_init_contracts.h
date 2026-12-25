/* Full declaration after the actual global table element type is complete. */
#ifndef PROOF_WEBSOCKET_INIT_CONTRACTS_H
#define PROOF_WEBSOCKET_INIT_CONTRACTS_H
#include "core/net.h"
#include "web_socket/web_socket.h"
extern WebSocket webSocketTable[WEB_SOCKET_MAX_COUNT];
/*@
   terminates \true;
   exits \false;
   assigns ((char *)webSocketTable)[0..sizeof(webSocketTable)-1] \from \nothing;
   assigns \result \from \nothing;
   ensures \result == NO_ERROR;
   ensures \initialized((char *)webSocketTable+(0..sizeof(webSocketTable)-1));
   ensures \forall integer k; 0<=k<sizeof(webSocketTable) ==> ((char *)webSocketTable)[k]==0;
*/
error_t webSocketInit(void);
#endif
