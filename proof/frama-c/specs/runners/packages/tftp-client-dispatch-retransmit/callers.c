#include <stdint.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void proofIpUnsupported(void){IpAddr a;a.length=1;bool_t b=ipCompAddr(&a,NULL);/*@ assert b==FALSE; */}
void proofIpZero(void){IpAddr a,b;a.length=0;b.length=0;bool_t v=ipCompAddr(&a,&b);/*@ assert v==TRUE; */}
void proofPacketUnsupported(void){TftpClientContext c;IpAddr a;a.length=1;tftpClientProcessPacket(&c,&a,69);}
void proofPacketMismatch(void){TftpClientContext c;IpAddr a;a.length=0;c.serverIpAddr.length=4;tftpClientProcessPacket(&c,&a,69);}
void proofPacketShort(void){TftpClientContext c;IpAddr a;a.length=0;c.serverIpAddr.length=0;c.inPacketLen=1;tftpClientProcessPacket(&c,&a,69);/*@ assert c.inPacketLen==1; */}
void proofPacketIgnored(void){TftpClientContext c;IpAddr a;a.length=0;c.serverIpAddr.length=0;c.inPacketLen=SIZE_MAX;c.inPacket[0]=255;c.inPacket[1]=255;tftpClientProcessPacket(&c,&a,69);/*@ assert c.inPacketLen==SIZE_MAX; */}
void proofPacketData(void){TftpClientContext c={0};IpAddr a={0};c.state=TFTP_CLIENT_STATE_RRQ;c.block=1;c.inPacketLen=5;c.inPacket[1]=TFTP_OPCODE_DATA;c.inPacket[3]=1;tftpClientProcessPacket(&c,&a,123);/*@ assert c.state==TFTP_CLIENT_STATE_DATA && c.serverTid==123 && c.inDataLen==1 && c.inDataPos==0; */}
void proofPacketAck(void){TftpClientContext c={0};IpAddr a={0};c.state=TFTP_CLIENT_STATE_WRQ;c.block=0;c.inPacketLen=4;c.inPacket[1]=TFTP_OPCODE_ACK;tftpClientProcessPacket(&c,&a,123);/*@ assert c.state==TFTP_CLIENT_STATE_ACK && c.serverTid==123 && c.outDataLen==0; */}
void proofPacketError(void){TftpClientContext c={0};IpAddr a={0};c.state=TFTP_CLIENT_STATE_RRQ;c.inPacketLen=4;c.inPacket[1]=TFTP_OPCODE_ERROR;tftpClientProcessPacket(&c,&a,123);/*@ assert c.state==TFTP_CLIENT_STATE_ERROR; */}
void proofRetransmitRrq(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_RRQ;c.serverPort=69;c.socket=NULL;c.outPacketLen=SIZE_MAX;error_t e=tftpClientRetransmitPacket(&c);/*@ assert e==ERROR_INVALID_PARAMETER && c.outPacketLen==SIZE_MAX && c.state==TFTP_CLIENT_STATE_RRQ; */}
void proofRetransmitAck(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_ACK;c.serverTid=123;c.socket=NULL;c.outPacketLen=0;error_t e=tftpClientRetransmitPacket(&c);/*@ assert e==ERROR_INVALID_PARAMETER && c.serverTid==123; */}
void proofRetransmitInvalid(void){TftpClientContext c={0};Socket s={0};NetContext n={0};s.type=255;s.netContext=&n;c.socket=&s;error_t e=tftpClientRetransmitPacket(&c);/*@ assert e==ERROR_INVALID_SOCKET; */}
void proofDataRetry(void){TftpClientContext c={0};TftpDataPacket p={0};c.state=TFTP_CLIENT_STATE_ACK;c.block=1;c.serverTid=123;tftpClientProcessDataPacket(&c,123,&p,sizeof p);/*@ assert c.state==TFTP_CLIENT_STATE_ACK; */}
void proofEventsRetry(void){TftpClientContext c={0};Socket s={0};NetContext n={0};s.type=SOCKET_TYPE_DGRAM;s.netContext=&n;c.socket=&s;c.state=TFTP_CLIENT_STATE_ACK;c.retransmitCount=0;(void)tftpClientProcessEvents(&c);}
