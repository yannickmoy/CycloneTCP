#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
void badOpenNull(void){tftpClientOpenConnection(NULL);}
void badOpenUninitialized(void){TftpClientContext c;tftpClientOpenConnection(&c);}
void badFileStorage(void){tftpClientOpenFile((TftpClientContext *)1,"",0);}
void badFileUninitialized(void){TftpClientContext c;tftpClientOpenFile(&c,"",0);}
void admittedOpenSocket(void){TftpClientContext c;c.socket=(Socket *)1;tftpClientOpenConnection(&c);}
void admittedOpenNetwork(void){TftpClientContext c;c.socket=NULL;c.netContext=NULL;tftpClientOpenConnection(&c);}
void admittedFileSocket(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_ERROR;c.socket=(Socket *)1;tftpClientOpenFile(&c,"",0);}
