#include <stdint.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void badIpSecond(void){IpAddr a;a.length=0;(void)ipCompAddr(&a,NULL);}
void badPacketSource(void){TftpClientContext c;tftpClientProcessPacket(&c,NULL,0);}
void badPacketLength(void){TftpClientContext c;IpAddr a;a.length=0;c.serverIpAddr.length=0;tftpClientProcessPacket(&c,&a,0);}
void badRetransmitState(void){TftpClientContext c;c.socket=NULL;c.outPacketLen=0;c.serverTid=0;c.serverPort=0;(void)tftpClientRetransmitPacket(&c);}
void admittedPacketReadonly(void){const TftpClientContext c={.serverIpAddr={0},.state=TFTP_CLIENT_STATE_RRQ,.block=1,.inPacket={0,TFTP_OPCODE_DATA,0,1},.inPacketLen=4};IpAddr a={0};tftpClientProcessPacket((TftpClientContext*)&c,&a,123);}
void admittedRetransmitSocket(void){TftpClientContext c={0};c.socket=(Socket*)1;(void)tftpClientRetransmitPacket(&c);}
void falseIpZero(void){IpAddr a={0};bool_t e=ipCompAddr(&a,&a);/*@ assert e==FALSE; */}
void falsePacketFrame(void){TftpClientContext c={0};IpAddr a={0};c.inPacketLen=1;tftpClientProcessPacket(&c,&a,0);/*@ assert c.inPacketLen==0; */}
void falseRetransmitError(void){TftpClientContext c={0};error_t e=tftpClientRetransmitPacket(&c);/*@ assert e==NO_ERROR; */}
