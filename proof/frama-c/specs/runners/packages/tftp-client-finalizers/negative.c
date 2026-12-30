#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
void badDeinitStorage(void) { tftpClientDeinit((TftpClientContext *)1); }
void badDeinitUninitialized(void) { TftpClientContext c; tftpClientDeinit(&c); }
void badFileStorage(void) { tftpClientCloseFile((TftpClientContext *)1); }
void badFileUninitialized(void) { TftpClientContext c; tftpClientCloseFile(&c); }
/* These meet the proposed member-only entry requirements but not actual cleanup storage. */
void admittedDeinitSocket(void) { TftpClientContext c; c.socket=(Socket *)1; tftpClientDeinit(&c); }
void admittedFileSocket(void) { TftpClientContext c; c.socket=(Socket *)1; tftpClientCloseFile(&c); }
