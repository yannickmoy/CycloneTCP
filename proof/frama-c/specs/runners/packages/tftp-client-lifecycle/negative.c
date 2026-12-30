#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
void badInit(void) { tftpClientInit((TftpClientContext *)1); }
void badCloseNull(void) { tftpClientCloseConnection(NULL); }
void badCloseUninitialized(void) { TftpClientContext c; tftpClientCloseConnection(&c); }
/* This entry domain is admitted by the broad close candidate but violates actual socketClose storage. */
void admittedCloseSocket(void) { TftpClientContext c; c.socket=(Socket *)1; tftpClientCloseConnection(&c); }
