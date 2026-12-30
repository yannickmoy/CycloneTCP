#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
/*@ terminates \true; exits \false; assigns \nothing; */
void proofDeinitAbsent(void) { tftpClientDeinit(NULL); }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofDeinitClosed(void) { TftpClientContext c; c.socket=NULL; tftpClientDeinit(&c); /*@ assert \forall integer i; 0<=i<sizeof(c) ==> ((unsigned char *)&c)[i]==0; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofDeinitUdp(void) { NetContext n={0}; Socket s={0}; TftpClientContext c; s.netContext=&n; s.type=SOCKET_TYPE_DGRAM; c.socket=&s; tftpClientDeinit(&c); /*@ assert c.socket==\null && s.type==SOCKET_TYPE_UNUSED; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileAbsent(void) { error_t e=tftpClientCloseFile(NULL); /*@ assert e==ERROR_INVALID_PARAMETER; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileClosed(void) { TftpClientContext c={0}; error_t e=tftpClientCloseFile(&c); /*@ assert e==NO_ERROR && c.state==TFTP_CLIENT_STATE_CLOSED && c.socket==\null; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileSparse(void) { TftpClientContext c; c.socket=NULL; error_t e=tftpClientCloseFile(&c); /*@ assert e==NO_ERROR && c.state==TFTP_CLIENT_STATE_CLOSED && c.socket==\null; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofFileUdp(void) { NetContext n={0}; Socket s={0}; TftpClientContext c; s.netContext=&n; s.type=SOCKET_TYPE_DGRAM; c.socket=&s; error_t e=tftpClientCloseFile(&c); /*@ assert e==NO_ERROR && c.state==TFTP_CLIENT_STATE_CLOSED && c.socket==\null && s.type==SOCKET_TYPE_UNUSED; */ }
