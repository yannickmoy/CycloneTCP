#include <stdint.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void badDataNull(void){tftpClientSendDataPacket(NULL);}
void badAckNull(void){tftpClientSendAckPacket(NULL);}
void badDataUninitialized(void){TftpClientContext c;c.block=0;c.socket=NULL;c.serverTid=69;tftpClientSendDataPacket(&c);}
void badAckUninitializedBlock(void){TftpClientContext c;c.socket=NULL;c.serverTid=69;tftpClientSendAckPacket(&c);}
void admittedDataSocket(void){TftpClientContext c={0};c.socket=(Socket*)1;tftpClientSendDataPacket(&c);}
void admittedAckSocket(void){TftpClientContext c={0};c.socket=(Socket*)1;tftpClientSendAckPacket(&c);}
void badSocketWritten(void){socketSendTo(NULL,NULL,0,NULL,0,(size_t*)1,0);}
