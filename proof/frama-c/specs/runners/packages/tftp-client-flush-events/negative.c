#include <stdint.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void badFlushState(void){TftpClientContext c;tftpClientFlushFile(&c);}
void badEventsNull(void){tftpClientProcessEvents(NULL);}
void badEventsUninit(void){TftpClientContext c;tftpClientProcessEvents(&c);}
void admittedFlushReadonly(void){const TftpClientContext c={.state=TFTP_CLIENT_STATE_ACK};tftpClientFlushFile((TftpClientContext*)&c);}
void admittedEventsSocket(void){TftpClientContext c;c.socket=(Socket*)1;tftpClientProcessEvents(&c);}
void falseFlushError(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_COMPLETE;error_t e=tftpClientFlushFile(&c);/*@ assert wrong_error: e==ERROR_WRITE_FAILED; */}
void falseEventsFrame(void){TftpClientContext c;c.socket=NULL;c.inPacketLen=7;tftpClientProcessEvents(&c);/*@ assert wrong_frame: c.inPacketLen==7; */}
