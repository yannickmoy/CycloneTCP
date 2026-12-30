#include <stdint.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void proofFlushNull(void){error_t e=tftpClientFlushFile(NULL);/*@ assert e==ERROR_INVALID_PARAMETER; */}
void proofFlushComplete(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_COMPLETE;error_t e=tftpClientFlushFile(&c);/*@ assert e==NO_ERROR && c.state==TFTP_CLIENT_STATE_COMPLETE; */}
void proofFlushRejected(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_CLOSED;error_t e=tftpClientFlushFile(&c);/*@ assert e==ERROR_WRITE_FAILED && c.state==TFTP_CLIENT_STATE_CLOSED; */}
void proofFlushDataNull(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_DATA;c.socket=NULL;error_t e=tftpClientFlushFile(&c);/*@ assert e==ERROR_INVALID_PARAMETER && c.inPacketLen==0; */}
void proofFlushAckNull(void){TftpClientContext c={0};c.state=TFTP_CLIENT_STATE_ACK;c.block=65535;error_t e=tftpClientFlushFile(&c);/*@ assert e==ERROR_INVALID_PARAMETER && c.block==0 && c.state==TFTP_CLIENT_STATE_LAST_DATA && c.inPacketLen==0; */}
void proofEventsNull(void){TftpClientContext c;c.socket=NULL;error_t e=tftpClientProcessEvents(&c);/*@ assert e==ERROR_INVALID_PARAMETER && c.inPacketLen==0; */}
void proofEventsInvalid(void){TftpClientContext c;Socket s={0};NetContext n={0};s.type=255;s.netContext=&n;c.socket=&s;error_t e=tftpClientProcessEvents(&c);/*@ assert e==ERROR_INVALID_SOCKET && c.inPacketLen==0; */}
void proofEventsFuture(void){TftpClientContext c={0};Socket s={0};NetContext n={0};s.type=SOCKET_TYPE_DGRAM;s.netContext=&n;c.socket=&s;c.state=TFTP_CLIENT_STATE_DATA;c.timestamp=0;c.retransmitCount=TFTP_CLIENT_MAX_RETRIES;error_t e=tftpClientProcessEvents(&c);/*@ assert e==ERROR_WOULD_BLOCK || e==ERROR_TIMEOUT; */}
void proofEventsExpired(void){TftpClientContext c={0};Socket s={0};NetContext n={0};s.type=SOCKET_TYPE_DGRAM;s.netContext=&n;c.socket=&s;c.state=TFTP_CLIENT_STATE_ACK;c.timestamp=UINT32_MAX;c.retransmitCount=TFTP_CLIENT_MAX_RETRIES;error_t e=tftpClientProcessEvents(&c);/*@ assert e==ERROR_WOULD_BLOCK || e==ERROR_TIMEOUT; */}
void proofReceiveNull(void){size_t n=7;error_t e=socketReceiveFrom(NULL,NULL,NULL,NULL,SIZE_MAX,&n,UINT_MAX);/*@ assert e==ERROR_INVALID_PARAMETER && n==0; */}
void proofWriterWait(void){TftpClientContext c={0};c.state=TFTP_CLIENT_STATE_DATA;char d=1;size_t n=7;error_t e=tftpClientWriteFile(&c,&d,1,&n,0);/*@ assert e==ERROR_INVALID_PARAMETER && n==0 && c.inPacketLen==0; */}
void proofReaderWait(void){TftpClientContext c={0};c.state=TFTP_CLIENT_STATE_ACK;char d;size_t n=7;error_t e=tftpClientReadFile(&c,&d,1,&n,0);/*@ assert e==ERROR_INVALID_PARAMETER && n==0 && c.inPacketLen==0; */}
