#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void badRrqNullName(void){TftpClientContext c={0};tftpClientSendRrqPacket(&c,NULL,"");}
void badWrqNullMode(void){TftpClientContext c={0};tftpClientSendWrqPacket(&c,"",NULL);}
void badRrqNullContext(void){tftpClientSendRrqPacket(NULL,"","");}
void badWrqUninitialized(void){TftpClientContext c;tftpClientSendWrqPacket(&c,"","");}
void admittedRrqSocket(void){TftpClientContext c;c.socket=(Socket*)1;c.serverPort=69;tftpClientSendRrqPacket(&c,"","");}
void admittedWrqSocket(void){TftpClientContext c;c.socket=(Socket*)1;c.serverPort=69;tftpClientSendWrqPacket(&c,"","");}
void admittedWrqOverlap(void){TftpClientContext c;c.socket=NULL;c.serverPort=69;c.outPacket[4]='a';c.outPacket[5]='b';c.outPacket[6]='c';c.outPacket[7]=0;tftpClientSendWrqPacket(&c,(char*)c.outPacket+4,"o");}
