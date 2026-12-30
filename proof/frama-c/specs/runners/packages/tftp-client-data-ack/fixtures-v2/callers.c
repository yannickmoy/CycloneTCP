#include <stdint.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
/*@ terminates \true; exits \false; */
void proofDataZero(void){TftpClientContext c={0};c.block=0x1234;c.serverTid=69;error_t e=tftpClientSendDataPacket(&c);
/*@ assert returned: e==ERROR_INVALID_PARAMETER; */
/*@ assert header: c.outPacket[0]==0&&c.outPacket[1]==3&&c.outPacket[2]==0x12&&c.outPacket[3]==0x34; */
/*@ assert count: c.outPacketLen==4&&c.retransmitCount==0; */}
/*@ terminates \true; exits \false; */
void proofDataWrap(void){TftpClientContext c={0};c.block=65535;c.serverTid=69;c.outDataLen=SIZE_MAX;error_t e=tftpClientSendDataPacket(&c);
/*@ assert returned: e==ERROR_INVALID_PARAMETER; */
/*@ assert count: c.outPacketLen==3&&c.retransmitCount==0; */}
/*@ terminates \true; exits \false; */
void proofAck(void){TftpClientContext c;c.block=0xabcd;c.socket=NULL;c.serverTid=69;error_t e=tftpClientSendAckPacket(&c);
/*@ assert returned: e==ERROR_INVALID_PARAMETER; */
/*@ assert header: c.outPacket[0]==0&&c.outPacket[1]==4&&c.outPacket[2]==0xab&&c.outPacket[3]==0xcd; */
/*@ assert count: c.outPacketLen==4&&c.retransmitCount==0; */}
/* These conjectures retain the unfinished non-NULL socket path. */
/*@ terminates \true; exits \false; */
void proofUnsupported(void){NetContext n={0};Socket s={0};TftpClientContext c={0};s.netContext=&n;s.type=SOCKET_TYPE_UNUSED;c.socket=&s;c.block=1;c.outDataLen=SIZE_MAX-3;c.serverTid=69;error_t d=tftpClientSendDataPacket(&c);error_t a=tftpClientSendAckPacket(&c);
/*@ assert returned: d==ERROR_INVALID_SOCKET&&a==ERROR_INVALID_SOCKET; */
/*@ assert count: c.outPacketLen==4; */}
/* Actual public-body bounded contexts, not session validity or general API closure. */
/*@ terminates \true; exits \false; */
void proofPublicWrite(void){TftpClientContext c={0};size_t written=0;uint8_t b='z';c.state=TFTP_CLIENT_STATE_ACK;c.block=65535;c.outDataLen=511;c.serverTid=69;error_t e=tftpClientWriteFile(&c,&b,1,&written,0);
/*@ assert observed: e==NO_ERROR&&written==1&&c.state==TFTP_CLIENT_STATE_DATA&&c.block==0&&c.outPacketLen==516; */}
/*@ terminates \true; exits \false; */
void proofPublicRead(void){TftpClientContext c={0};size_t received=0;uint8_t b=0;c.state=TFTP_CLIENT_STATE_DATA;c.block=65535;c.inDataLen=1;c.inPacket[4]='x';c.serverTid=69;error_t e=tftpClientReadFile(&c,&b,1,&received,0);
/*@ assert observed: e==NO_ERROR&&received==1&&b=='x'&&c.block==0&&c.state==TFTP_CLIENT_STATE_COMPLETE; */
/*@ assert cached_block: c.outPacket[2]==255&&c.outPacket[3]==255; */}
/*@ terminates \true; exits \false; */
void proofPublicFlush(void){TftpClientContext c={0};c.state=TFTP_CLIENT_STATE_ACK;c.block=3;c.serverTid=69;c.inPacketLen=123;error_t e=tftpClientFlushFile(&c);
/*@ assert observed: e==ERROR_INVALID_PARAMETER&&c.state==TFTP_CLIENT_STATE_LAST_DATA&&c.block==4&&c.inPacketLen==0&&c.outPacketLen==4; */}
/*@ terminates \true; exits \false; */
void proofSocketNull(void){size_t written=7;error_t a=socketSendTo(NULL,NULL,0,NULL,SIZE_MAX,NULL,UINT_MAX);error_t b=socketSendTo(NULL,NULL,0,NULL,SIZE_MAX,&written,UINT_MAX);
/*@ assert returned: a==ERROR_INVALID_PARAMETER&&b==ERROR_INVALID_PARAMETER&&written==0; */}
