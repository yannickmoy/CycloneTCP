/* Error-only allocator fault injection; successful allocations delegate to libc. */
#define _GNU_SOURCE
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
extern volatile systime_t systemTicks;
void *__real_malloc(size_t n);
static unsigned fail_alloc, failures, allocations, checks;
void *__wrap_malloc(size_t n){if(fail_alloc){failures++;return NULL;}allocations++;return __real_malloc(n);}
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"check %u line %d\n",checks,__LINE__);abort();}}while(0)
static void init(NetContext*n,TftpClientContext*c){memset(n,0,sizeof *n);n->entropy=17;for(unsigned i=0;i<SOCKET_MAX_COUNT;i++)n->socketTable[i].descriptor=i;memset(c,0,sizeof *c);c->netContext=n;c->serverPort=69;}
int main(void){
 NetContext n;TftpClientContext c;unsigned scenarios=0;
 for(unsigned mode=0;mode<4;mode++){
  init(&n,&c);systemTicks=100;fail_alloc=1;unsigned old=failures;
  error_t e=tftpClientOpenFile(&c,"file",mode);CHECK(failures==old+1);CHECK(c.outPacketLen==((mode&TFTP_FILE_MODE_NETASCII)?16:13));CHECK(c.timestamp==100);CHECK(c.retransmitCount==0);
#ifdef EXPECT_FIXED
  CHECK(e==ERROR_OUT_OF_MEMORY);CHECK(c.socket==NULL);CHECK(c.state==TFTP_CLIENT_STATE_CLOSED);CHECK(n.socketTable[0].type==SOCKET_TYPE_UNUSED);
#else
  CHECK(e==ERROR_WOULD_BLOCK);CHECK(c.socket==&n.socketTable[0]);CHECK(c.state==((mode&TFTP_FILE_MODE_WRITE)?TFTP_CLIENT_STATE_WRQ:TFTP_CLIENT_STATE_RRQ));
#endif
  systemTicks=100+TFTP_CLIENT_TIMEOUT;old=failures;e=tftpClientOpenFile(&c,"file",mode);CHECK(failures==old+1);
#ifdef EXPECT_FIXED
  CHECK(e==ERROR_OUT_OF_MEMORY);CHECK(c.socket==NULL);CHECK(c.state==TFTP_CLIENT_STATE_CLOSED);CHECK(c.retransmitCount==0);
#else
  CHECK(e==ERROR_WOULD_BLOCK);CHECK(c.retransmitCount==1);
#endif
  /* Release allocation pressure: actual buffer allocation succeeds, then the
     intentionally invalid destination reaches udpSendBuffer's real error. */
  fail_alloc=0;unsigned prior_alloc=allocations;systemTicks+=TFTP_CLIENT_TIMEOUT;e=tftpClientOpenFile(&c,"file",mode);CHECK(allocations>prior_alloc);
#ifdef EXPECT_FIXED
  CHECK(e==ERROR_FAILURE);CHECK(c.socket==NULL);CHECK(c.state==TFTP_CLIENT_STATE_CLOSED);
#else
  CHECK(e==ERROR_WOULD_BLOCK);CHECK(c.retransmitCount==2);tftpClientCloseConnection(&c);
#endif
  /* A transfer already waiting for a peer keeps its timed retry behavior.
     Construct it through actual OpenConnection and request formatter. */
  init(&n,&c);systemTicks=500;CHECK(tftpClientOpenConnection(&c)==NO_ERROR);fail_alloc=1;
  e=(mode&TFTP_FILE_MODE_WRITE)?tftpClientSendWrqPacket(&c,"file",(mode&TFTP_FILE_MODE_NETASCII)?"netascii":"octet"):tftpClientSendRrqPacket(&c,"file",(mode&TFTP_FILE_MODE_NETASCII)?"netascii":"octet");CHECK(e==ERROR_OUT_OF_MEMORY);
  c.state=(mode&TFTP_FILE_MODE_WRITE)?TFTP_CLIENT_STATE_WRQ:TFTP_CLIENT_STATE_RRQ;c.block=(mode&TFTP_FILE_MODE_WRITE)?0:1;
  old=failures;systemTicks=500+TFTP_CLIENT_TIMEOUT-1;CHECK(tftpClientProcessEvents(&c)==ERROR_WOULD_BLOCK);CHECK(failures==old&&c.retransmitCount==0);
  systemTicks++;CHECK(tftpClientProcessEvents(&c)==ERROR_WOULD_BLOCK);CHECK(failures==old+1&&c.retransmitCount==1);CHECK(c.timestamp==systemTicks);CHECK(c.socket!=NULL);
  c.retransmitCount=TFTP_CLIENT_MAX_RETRIES;systemTicks+=TFTP_CLIENT_TIMEOUT;old=failures;CHECK(tftpClientProcessEvents(&c)==ERROR_TIMEOUT);CHECK(failures==old);tftpClientCloseConnection(&c);scenarios++;
 }
 fail_alloc=0;printf("transient checks=%u scenarios=%u failed_allocations=%u libc_allocations=%u\n",checks,scenarios,failures,allocations);return 0;
}
