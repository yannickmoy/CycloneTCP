/* Contracts checked against actual core/socket.c and no-RTOS lock bodies. */
#ifndef PROOF_BSD_TIMEOUT_HELPER_H
#define PROOF_BSD_TIMEOUT_HELPER_H
#include "core/net.h"
#include "core/socket.h"
#ifndef _OS_PORT_NONE_H
#error Proof timeout helper requires the actual no-RTOS backend
#endif
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed uint32 timeout profile");
/*@
   requires socket==\null || \valid(socket);
   requires socket!=\null ==> \initialized(&socket->netContext);
   requires socket!=\null ==> \valid(socket->netContext);
   terminates \true;
   exits \false;
   behavior null_socket:
      assumes socket==\null;
      assigns \result \from indirect:socket;
      ensures \result==ERROR_INVALID_PARAMETER;
   behavior live_socket:
      assumes socket!=\null;
      assigns socket->timeout \from timeout,indirect:socket;
      assigns \result \from indirect:socket;
      ensures \result==NO_ERROR;
      ensures socket->timeout==timeout;
      ensures \initialized(&socket->timeout);
   complete behaviors;
   disjoint behaviors;
*/
error_t socketSetTimeout(Socket *socket,systime_t timeout);
#endif
