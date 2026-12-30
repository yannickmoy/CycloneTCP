#include <stdint.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
void badWriteCount(void){TftpClientContext c;static const size_t n=3;tftpClientWriteFile(&c,NULL,0,(size_t*)&n,0);}
void badReadCount(void){TftpClientContext c;char d;static const size_t n=3;tftpClientReadFile(&c,&d,0,(size_t*)&n,0);}
void badWriteState(void){TftpClientContext c;char d=1;tftpClientWriteFile(&c,&d,1,NULL,0);}
void badReadState(void){TftpClientContext c;char d;size_t n;tftpClientReadFile(&c,&d,1,&n,0);}
void admittedWriteCopy(void){TftpClientContext c={0};char d[1]={1};c.state=TFTP_CLIENT_STATE_ACK;tftpClientWriteFile(&c,d,2,NULL,0);}
void admittedReadCopy(void){TftpClientContext c={0};char d;size_t n;c.state=TFTP_CLIENT_STATE_DATA;c.inDataPos=512;c.inDataLen=513;tftpClientReadFile(&c,&d,1,&n,0);}
void admittedWriteSocket(void){TftpClientContext c={0};char d=1;c.state=TFTP_CLIENT_STATE_DATA;c.socket=(Socket*)1;tftpClientWriteFile(&c,&d,1,NULL,0);}
void admittedReadSocket(void){TftpClientContext c={0};char d;size_t n;c.state=TFTP_CLIENT_STATE_ACK;c.socket=(Socket*)1;tftpClientReadFile(&c,&d,1,&n,0);}
void falseReadCountBound(void){TftpClientContext c={0};char d[2];c.state=TFTP_CLIENT_STATE_DATA;c.inDataLen=8;tftpClientReadFile(&c,d,2,&c.inDataPos,0);/*@ assert incorrect_count_bound: c.inDataPos<=2; */}
void falseWriteError(void){TftpClientContext c={0};char d=1;c.state=TFTP_CLIENT_STATE_ACK;c.outDataLen=511;error_t e=tftpClientWriteFile(&c,&d,1,NULL,0);/*@ assert incorrect_propagation: e==ERROR_INVALID_PARAMETER; */}
