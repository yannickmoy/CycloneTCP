/* Assumed contracts of the socket and TLS services behind the application transports: they return, write only the named outputs, and any result is possible. */
#include "core/net.h"
#include "core/socket.h"
#include "tls/tls.h"
#include "os.h"
extern Socket proofSocket; extern TlsContext proofTls;
#define SOCK requires socket == &proofSocket;
#define TLSC requires context == &proofTls;
#define OUT(data, n, size) requires size > 0 ==> \valid((char *)data + (0 .. size - 1)); requires n == \null || \valid(n); \
   terminates \true; assigns ((char *)data)[0 .. size - 1], *n, \result \from size, indirect:flags; ensures n != \null ==> \initialized(n) && *n <= size; \
   ensures \result == NO_ERROR && n != \null ==> \initialized((char *)data + (0 .. *n - 1));
#define INP(data, n, length) requires length > 0 ==> \valid_read((char *)data + (0 .. length - 1)); requires n == \null || \valid(n); \
   terminates \true; assigns *n, \result \from length, indirect:flags; ensures n != \null ==> \initialized(n) && *n <= length;
/*@ terminates \true; exits \false; assigns \result \from &proofSocket, type, protocol; ensures \result == \null || \result == &proofSocket; */ Socket *socketOpen(uint_t type, uint_t protocol);
/*@ terminates \true; exits \false; assigns \result \from &proofSocket, type, protocol; ensures \result == \null || \result == &proofSocket; */ Socket *socketOpenEx(NetContext *context, uint_t type, uint_t protocol);
/*@ SOCK terminates \true; assigns \result \from indirect:interface; exits \false; */ error_t socketBindToInterface(Socket *socket, NetInterface *interface);
/*@ SOCK terminates \true; assigns \result \from timeout; exits \false; */ error_t socketSetTimeout(Socket *socket, systime_t timeout);
/*@ SOCK requires \valid_read(remoteIpAddr); terminates \true; assigns \result \from *remoteIpAddr, remotePort; exits \false; */ error_t socketConnect(Socket *socket, const IpAddr *remoteIpAddr, uint16_t remotePort);
/*@ SOCK terminates \true; assigns \result \from how; exits \false; */ error_t socketShutdown(Socket *socket, uint_t how);
/*@ SOCK terminates \true; assigns \nothing; exits \false; */ void socketClose(Socket *socket);
/*@ SOCK INP(data, written, length) exits \false; */ error_t socketSend(Socket *socket, const void *data, size_t length, size_t *written, uint_t flags);
/*@ SOCK OUT(data, received, size) exits \false; */ error_t socketReceive(Socket *socket, void *data, size_t size, size_t *received, uint_t flags);
/*@ terminates \true; exits \false; assigns \result \from &proofTls; ensures \result == \null || \result == &proofTls; */ TlsContext *tlsInit(void);
/*@ TLSC terminates \true; assigns \result \from entity; exits \false; */ error_t tlsSetConnectionEnd(TlsContext *context, TlsConnectionEnd entity);
/*@ TLSC terminates \true; assigns \result \from indirect:handle; exits \false; */ error_t tlsSetSocketCallbacks(TlsContext *context, TlsSocketSendCallback socketSendCallback, TlsSocketReceiveCallback socketReceiveCallback, TlsSocketHandle handle);
/*@ TLSC terminates \true; assigns \result \from txBufferSize, rxBufferSize; exits \false; */ error_t tlsSetBufferSize(TlsContext *context, size_t txBufferSize, size_t rxBufferSize);
/*@ TLSC requires \valid_read(session); terminates \true; assigns \result \from *session; exits \false; */ error_t tlsRestoreSessionState(TlsContext *context, const TlsSessionState *session);
/*@ TLSC requires \valid(session); terminates \true; assigns *session, \result \from \nothing; exits \false; */ error_t tlsSaveSessionState(const TlsContext *context, TlsSessionState *session);
/*@ TLSC terminates \true; assigns \result \from \nothing; exits \false; */ error_t tlsConnect(TlsContext *context);
/*@ TLSC terminates \true; assigns \result \from \nothing; exits \false; */ error_t tlsShutdown(TlsContext *context);
/*@ TLSC terminates \true; assigns \nothing; exits \false; */ void tlsFree(TlsContext *context);
/*@ TLSC INP(data, written, length) exits \false; */ error_t tlsWrite(TlsContext *context, const void *data, size_t length, size_t *written, uint_t flags);
/*@ TLSC OUT(data, received, size) exits \false; */ error_t tlsRead(TlsContext *context, void *data, size_t size, size_t *received, uint_t flags);
