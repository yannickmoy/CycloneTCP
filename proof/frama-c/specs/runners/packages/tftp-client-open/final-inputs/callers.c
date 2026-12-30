#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
/* Actual fixture initialization; no assumed helper/frame bridge. */
/*@ terminates \true; exits \false; assigns \nothing; */
void proofOpenAvailable(void) { NetContext n={0}; TftpClientContext c={0}; c.netContext=&n; error_t e=tftpClientOpenConnection(&c); /*@ assert e==NO_ERROR && c.socket==&n.socketTable[0]; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofOpenFull(void) { NetContext n={0}; TftpClientContext c; c.socket=NULL;c.netContext=&n;
 unsigned i; /*@ loop invariant 0<=i<=SOCKET_MAX_COUNT; loop invariant \forall integer j;0<=j<i ==> n.socketTable[j].type==SOCKET_TYPE_DGRAM; loop assigns i,n.socketTable[0 .. SOCKET_MAX_COUNT-1].type; loop variant SOCKET_MAX_COUNT-i; */
 for(i=0;i<SOCKET_MAX_COUNT;i++)n.socketTable[i].type=SOCKET_TYPE_DGRAM;
 error_t e=tftpClientOpenConnection(&c); /*@ assert e==ERROR_OPEN_FAILED && c.socket==\null; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileAbsent(void) { error_t e=tftpClientOpenFile(NULL,NULL,0); /*@ assert e==ERROR_INVALID_PARAMETER; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileNullName(void) { TftpClientContext c; error_t e=tftpClientOpenFile(&c,NULL,1); /*@ assert e==ERROR_INVALID_PARAMETER; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileReadReady(void) { TftpClientContext c; c.state=TFTP_CLIENT_STATE_DATA;error_t e=tftpClientOpenFile(&c,"",0); /*@ assert e==NO_ERROR && c.state==TFTP_CLIENT_STATE_DATA; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileWriteReady(void) { TftpClientContext c; c.state=TFTP_CLIENT_STATE_ACK;error_t e=tftpClientOpenFile(&c,"",TFTP_FILE_MODE_WRITE); /*@ assert e==NO_ERROR && c.state==TFTP_CLIENT_STATE_ACK; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileRejected(void) { TftpClientContext c; c.socket=NULL;c.state=TFTP_CLIENT_STATE_ERROR;error_t e=tftpClientOpenFile(&c,"",0); /*@ assert e==ERROR_OPEN_FAILED && c.state==TFTP_CLIENT_STATE_CLOSED; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileFull(void) { NetContext n={0}; TftpClientContext c; c.socket=NULL;c.netContext=&n;c.state=TFTP_CLIENT_STATE_CLOSED;
 unsigned i; /*@ loop invariant 0<=i<=SOCKET_MAX_COUNT; loop invariant \forall integer j;0<=j<i ==> n.socketTable[j].type==SOCKET_TYPE_DGRAM; loop assigns i,n.socketTable[0 .. SOCKET_MAX_COUNT-1].type; loop variant SOCKET_MAX_COUNT-i; */
 for(i=0;i<SOCKET_MAX_COUNT;i++)n.socketTable[i].type=SOCKET_TYPE_DGRAM;
 error_t e=tftpClientOpenFile(&c,"",0); /*@ assert e==ERROR_OPEN_FAILED && c.socket==\null && c.state==TFTP_CLIENT_STATE_CLOSED; */ }

/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileLongRead(void) {
 static const char filename[]="xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx";
 NetContext n={0}; TftpClientContext c={0}; c.netContext=&n;
 error_t e=tftpClientOpenFile(&c,filename,0);
 /*@ assert e==ERROR_INVALID_PARAMETER && c.state==TFTP_CLIENT_STATE_CLOSED && c.socket==\null && c.block==0; */
}

/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileLongWrite(void) {
 static const char filename[]="xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx";
 NetContext n={0}; TftpClientContext c={0}; c.netContext=&n;
 error_t e=tftpClientOpenFile(&c,filename,TFTP_FILE_MODE_WRITE);
 /*@ assert e==ERROR_INVALID_PARAMETER && c.state==TFTP_CLIENT_STATE_CLOSED && c.socket==\null && c.block==0; */
}
