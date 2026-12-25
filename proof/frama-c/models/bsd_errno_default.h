/* Verified only against the actual core/bsd_socket_misc.c helper in the
 * profile whose BSD_SOCKET_SET_ERRNO expansion is empty. The guard rejects
 * custom hooks; it does not assume their effects away. */
#ifndef PROOF_BSD_ERRNO_DEFAULT_H
#define PROOF_BSD_ERRNO_DEFAULT_H
#include "core/bsd_socket_misc.h"
#define PROOF_BSD_ERRNO_STRINGIFY_INNER(x) #x
#define PROOF_BSD_ERRNO_STRINGIFY(x) PROOF_BSD_ERRNO_STRINGIFY_INNER(x)
_Static_assert(sizeof(PROOF_BSD_ERRNO_STRINGIFY(BSD_SOCKET_SET_ERRNO(0)))==1,
   "proof requires empty BSD_SOCKET_SET_ERRNO expansion");
#undef PROOF_BSD_ERRNO_STRINGIFY
#undef PROOF_BSD_ERRNO_STRINGIFY_INNER
/*@ requires socket == \null || \valid(socket);
    terminates \true;
    exits \false;
    assigns socket->errnoCode \from errnoCode, indirect:socket;
    ensures socket != \null ==> socket->errnoCode == (int_t)errnoCode;
    ensures socket != \null ==> \initialized(&socket->errnoCode);
*/
void socketSetErrnoCode(Socket *socket, uint_t errnoCode);
#endif
