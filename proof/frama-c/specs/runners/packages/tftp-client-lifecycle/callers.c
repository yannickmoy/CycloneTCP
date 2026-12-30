#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
/*@ terminates \true; exits \false; assigns \nothing; */
void proofInitNull(void) { error_t e=tftpClientInit(NULL); /*@ assert e==ERROR_INVALID_PARAMETER; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofInit(void) { TftpClientContext c; error_t e=tftpClientInit(&c); /*@ assert e==NO_ERROR && c.socket==\null && c.state==TFTP_CLIENT_STATE_CLOSED; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofCloseNull(void) { TftpClientContext c; c.socket=NULL; tftpClientCloseConnection(&c); /*@ assert c.socket==\null; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofCloseReadonly(void) { const TftpClientContext c={0}; tftpClientCloseConnection((TftpClientContext *)&c); }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofCloseUdp(void) { NetContext n={0}; Socket s={0}; TftpClientContext c; s.netContext=&n; s.type=SOCKET_TYPE_DGRAM; c.socket=&s; tftpClientCloseConnection(&c); /*@ assert c.socket==\null && s.type==SOCKET_TYPE_UNUSED; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofDeinit(void) { TftpClientContext c; c.socket=NULL; tftpClientDeinit(&c); /*@ assert c.state==0 && c.socket==\null; */ }
/*@ terminates \true; exits \false; assigns \nothing; */
void proofCloseFile(void) { TftpClientContext c; c.socket=NULL; error_t e=tftpClientCloseFile(&c); /*@ assert e==NO_ERROR && c.state==TFTP_CLIENT_STATE_CLOSED; */ }
