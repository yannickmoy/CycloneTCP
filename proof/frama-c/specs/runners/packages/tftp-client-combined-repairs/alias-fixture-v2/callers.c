#include <stdint.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void proofWriteNull(void){size_t w=7;error_t e=tftpClientWriteFile(NULL,NULL,SIZE_MAX,&w,UINT_MAX);/*@ assert e==ERROR_INVALID_PARAMETER && w==7; */}
void proofWriteZero(void){TftpClientContext c;size_t w=7;error_t e=tftpClientWriteFile(&c,NULL,0,&w,UINT_MAX);/*@ assert e==NO_ERROR && w==0; */}
void proofWriteClosed(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_CLOSED;char d;size_t w=7;error_t e=tftpClientWriteFile(&c,&d,SIZE_MAX,&w,0);/*@ assert e==ERROR_WRITE_FAILED && w==0; */}
void proofWriteCopy(void){TftpClientContext c={0};char d[2]={11,22};size_t w;c.state=TFTP_CLIENT_STATE_ACK;c.outDataLen=3;error_t e=tftpClientWriteFile(&c,d,2,&w,0);/*@ assert e==NO_ERROR && w==2 && c.outDataLen==5; */ /*@ assert c.outPacket[7]==11 && c.outPacket[8]==22; */}
void proofWriteFull(void){TftpClientContext c={0};char d=3;size_t w=7;c.state=TFTP_CLIENT_STATE_ACK;c.outDataLen=512;error_t e=tftpClientWriteFile(&c,&d,1,&w,0);/*@ assert e==ERROR_INVALID_PARAMETER && w==0 && c.state==TFTP_CLIENT_STATE_DATA; */}
void proofReadRejected(void){size_t w=7;error_t e=tftpClientReadFile(NULL,NULL,0,&w,0);/*@ assert e==ERROR_INVALID_PARAMETER && w==7; */}
void proofReadZero(void){TftpClientContext c;char d;size_t n=7;error_t e=tftpClientReadFile(&c,&d,0,&n,UINT_MAX);/*@ assert e==NO_ERROR && n==0; */}
void proofReadCopy(void){TftpClientContext c={0};char d[2];size_t n=7;c.state=TFTP_CLIENT_STATE_DATA;c.inDataLen=8;c.inPacket[4]=11;c.inPacket[5]=22;error_t e=tftpClientReadFile(&c,d,2,&n,0);/*@ assert e==NO_ERROR && n==2 && c.inDataPos==2; */ /*@ assert d[0]==11 && d[1]==22; */}
void proofReadAlias(void){TftpClientContext c={0};char d[2];c.state=TFTP_CLIENT_STATE_DATA;c.inDataLen=8;error_t e=tftpClientReadFile(&c,d,2,&c.inDataPos,0);/*@ assert e==NO_ERROR && c.inDataPos==2; */}
void proofReadEof(void){TftpClientContext c;c.state=TFTP_CLIENT_STATE_COMPLETE;char d;size_t n=7;error_t e=tftpClientReadFile(&c,&d,SIZE_MAX,&n,0);/*@ assert e==ERROR_END_OF_STREAM && n==0; */}
void proofEventsNull(void){TftpClientContext c;c.socket=NULL;error_t e=tftpClientProcessEvents(&c);/*@ assert e==ERROR_INVALID_PARAMETER && c.inPacketLen==0; */}
void proofReceiveNull(void){size_t n=7;error_t e=socketReceiveFrom(NULL,NULL,NULL,NULL,SIZE_MAX,&n,UINT_MAX);/*@ assert e==ERROR_INVALID_PARAMETER && n==0; */}
