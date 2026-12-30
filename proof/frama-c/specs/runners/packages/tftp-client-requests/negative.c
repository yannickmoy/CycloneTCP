#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void badRrqNullName(void){TftpClientContext c={0};tftpClientSendRrqPacket(&c,NULL,"");}
void badWrqNullMode(void){TftpClientContext c={0};tftpClientSendWrqPacket(&c,"",NULL);}
void badRrqNullContext(void){tftpClientSendRrqPacket(NULL,"","");}
void badWrqUninitialized(void){TftpClientContext c;tftpClientSendWrqPacket(&c,"","");}
void admittedRrqSocket(void){TftpClientContext c;c.socket=(Socket*)1;c.serverPort=69;tftpClientSendRrqPacket(&c,"","");}
void admittedWrqSocket(void){TftpClientContext c;c.socket=(Socket*)1;c.serverPort=69;tftpClientSendWrqPacket(&c,"","");}
