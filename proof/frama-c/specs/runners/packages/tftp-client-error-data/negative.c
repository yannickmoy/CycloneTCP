#include <stdint.h>
#include "core/net.h"
#include "core/socket.h"
#include "tftp/tftp_client_misc.h"
void badErrorNull(void){tftpClientSendErrorPacket(NULL,0,"");}
void badErrorString(void){TftpClientContext c={0};tftpClientSendErrorPacket(&c,0,NULL);}
void badDataNull(void){TftpDataPacket p={0};tftpClientProcessDataPacket(NULL,0,&p,4);}
void badDataPacket(void){TftpClientContext c={0};c.state=TFTP_CLIENT_STATE_RRQ;tftpClientProcessDataPacket(&c,0,NULL,4);}
void badDataState(void){TftpClientContext c;TftpDataPacket p={0};tftpClientProcessDataPacket(&c,0,&p,4);}
void admittedErrorSocket(void){TftpClientContext c={0};c.socket=(Socket*)1;tftpClientSendErrorPacket(&c,0,"x");}
void admittedDataSocket(void){TftpClientContext c={0};TftpDataPacket p={0};c.state=TFTP_CLIENT_STATE_ACK;c.block=1;c.socket=(Socket*)1;tftpClientProcessDataPacket(&c,0,&p,4);}
void admittedErrorOverlap(void){TftpClientContext c={0};c.outPacket[5]='a';c.outPacket[6]='b';c.outPacket[7]=0;tftpClientSendErrorPacket(&c,0,(const char*)c.outPacket+5);}
void badSocketWritten(void){socketSendTo(NULL,NULL,0,NULL,0,(size_t*)1,0);}
