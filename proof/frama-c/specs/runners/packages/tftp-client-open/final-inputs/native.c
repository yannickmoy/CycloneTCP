#define EXPECT_FIXED 1
#define _GNU_SOURCE
#include <unistd.h>
#include <sys/mman.h>
#include <stddef.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
#include "core/net-unit.c"
extern volatile systime_t systemTicks;
static unsigned checks,request_error_cases;
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"check %u line %d\n",checks,__LINE__);abort();}}while(0)
static void init_table(NetContext *n,unsigned free_slot){memset(n,0,sizeof *n);for(unsigned i=0;i<SOCKET_MAX_COUNT;i++){n->socketTable[i].type=i==free_slot?SOCKET_TYPE_UNUSED:SOCKET_TYPE_DGRAM;n->socketTable[i].localPort=1;n->socketTable[i].descriptor=100+i;n->socketTable[i].event=(i&1)!=0;}n->entropy=17;}
static TftpClientContext *readonly_context(TftpClientState state,NetContext *n){long p=sysconf(_SC_PAGESIZE);CHECK(p>0&&sizeof(TftpClientContext)<=(size_t)p);TftpClientContext *c=mmap(NULL,(size_t)p,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(c!=MAP_FAILED);memset(c,0,sizeof *c);c->state=state;c->netContext=n;CHECK(mprotect(c,(size_t)p,PROT_READ)==0);return c;}
int main(int argc,char **argv){NetContext n,ne;TftpClientContext c,ce;NetInterface iface={0};systemTicks=0;
 if(argc>1){init_table(&n,0);memset(&c,0,sizeof c);c.netContext=&n;
  if(!strcmp(argv[1],"open-null"))tftpClientOpenConnection(NULL);
  else if(!strcmp(argv[1],"open-readonly"))tftpClientOpenConnection(readonly_context(TFTP_CLIENT_STATE_CLOSED,&n));
  else if(!strcmp(argv[1],"file-invalid"))tftpClientOpenFile((TftpClientContext *)1,"",0);
  else if(!strcmp(argv[1],"file-readonly"))tftpClientOpenFile(readonly_context(TFTP_CLIENT_STATE_ERROR,&n),"",0);
  else if(!strcmp(argv[1],"open-socket")){c.socket=(Socket *)1;tftpClientOpenConnection(&c);}
  else if(!strcmp(argv[1],"file-socket")){c.socket=(Socket *)1;c.state=TFTP_CLIENT_STATE_ERROR;tftpClientOpenFile(&c,"",0);}
  else if(!strcmp(argv[1],"open-network")){c.netContext=NULL;tftpClientOpenConnection(&c);}
  else if(!strcmp(argv[1],"file-name"))tftpClientOpenFile(&c,(const char *)1,0);
  else if(!strcmp(argv[1],"false-open")){error_t e=tftpClientOpenConnection(&c);CHECK(e==ERROR_OPEN_FAILED);}
  else if(!strcmp(argv[1],"false-file")){c.state=TFTP_CLIENT_STATE_DATA;CHECK(tftpClientOpenFile(&c,"",0)==ERROR_OPEN_FAILED);}
  else abort();return 71;
 }
 CHECK(tftpClientOpenFile(NULL,NULL,0)==ERROR_INVALID_PARAMETER);CHECK(tftpClientOpenFile((TftpClientContext *)1,NULL,UINT_MAX)==ERROR_INVALID_PARAMETER);
 for(unsigned mode=0;mode<256;mode++){
  memset(&c,0x71,sizeof c);c.state=(mode&TFTP_FILE_MODE_WRITE)?TFTP_CLIENT_STATE_ACK:TFTP_CLIENT_STATE_DATA;memcpy(&ce,&c,sizeof c);CHECK(tftpClientOpenFile(&c,(const char *)1,mode)==NO_ERROR);CHECK(!memcmp(&c,&ce,sizeof c));
  c.state=TFTP_CLIENT_STATE_ERROR;c.socket=NULL;memcpy(&ce,&c,sizeof c);ce.state=TFTP_CLIENT_STATE_CLOSED;CHECK(tftpClientOpenFile(&c,(const char *)1,mode)==ERROR_OPEN_FAILED);CHECK(!memcmp(&c,&ce,sizeof c));
 }
 for(unsigned mode=0;mode<2;mode++){TftpClientContext *ro=readonly_context(mode?TFTP_CLIENT_STATE_ACK:TFTP_CLIENT_STATE_DATA,NULL);CHECK(tftpClientOpenFile(ro,(const char *)1,mode?TFTP_FILE_MODE_WRITE:0)==NO_ERROR);CHECK(munmap(ro,(size_t)sysconf(_SC_PAGESIZE))==0);}
 for(unsigned slot=0;slot<=SOCKET_MAX_COUNT;slot++)for(unsigned inter=0;inter<3;inter++){
  init_table(&n,slot);memcpy(&ne,&n,sizeof n);memset(&c,0x63,sizeof c);c.socket=NULL;c.netContext=&n;c.interface=inter==0?NULL:inter==1?&iface:(NetInterface *)1;memcpy(&ce,&c,sizeof c);
  error_t e=tftpClientOpenConnection(&c);
  if(slot==SOCKET_MAX_COUNT){CHECK(e==ERROR_OPEN_FAILED);CHECK(c.socket==NULL);}
  else {Socket *s=&n.socketTable[slot];CHECK(e==NO_ERROR);CHECK(c.socket==s);CHECK(s->type==SOCKET_TYPE_DGRAM&&s->protocol==SOCKET_IP_PROTO_UDP);CHECK(s->descriptor==100+slot);CHECK(s->event==((slot&1)!=0));CHECK(s->interface==c.interface);CHECK(s->timeout==TFTP_CLIENT_TICK_INTERVAL);CHECK(s->netContext==&n);CHECK(s->localPort>=SOCKET_EPHEMERAL_PORT_MIN&&s->localPort<=SOCKET_EPHEMERAL_PORT_MAX);CHECK(s->receiveQueue==NULL);memcpy(&ne.socketTable[slot],s,sizeof *s);}
  /* RNG state and selected socket are actual effects; all other network bytes must match. */
  memcpy(&ne.randState,&n.randState,sizeof n.randState);CHECK(!memcmp(&n,&ne,sizeof n));ce.socket=c.socket;CHECK(!memcmp(&c,&ce,sizeof c));
 }
 for(unsigned mode=0;mode<4;mode++){
  init_table(&n,SOCKET_MAX_COUNT);memset(&c,0x28,sizeof c);c.socket=NULL;c.netContext=&n;c.state=TFTP_CLIENT_STATE_CLOSED;memcpy(&ce,&c,sizeof c);CHECK(tftpClientOpenFile(&c,(const char *)1,mode)==ERROR_OPEN_FAILED);CHECK(!memcmp(&c,&ce,sizeof c));
 }
 /* Actual cleanup/reallocation of an existing UDP socket. */
 init_table(&n,SOCKET_MAX_COUNT);memset(&c,0,sizeof c);c.netContext=&n;c.socket=&n.socketTable[5];c.socket->netContext=&n;CHECK(tftpClientOpenConnection(&c)==NO_ERROR);CHECK(c.socket==&n.socketTable[5]);
 /* Valid long strings: direct helpers reject; public call presently discards that error. */
 char filename[514];memset(filename,'x',sizeof filename-1);filename[sizeof filename-1]=0;
 for(unsigned mode=0;mode<4;mode++){
  init_table(&n,0);netDefaultContext=&n;CHECK(tftpClientInit(&c)==NO_ERROR);CHECK(tftpClientBindToInterface(&c,&iface)==NO_ERROR);memcpy(&ce,&c,sizeof c);
  error_t direct=(mode&TFTP_FILE_MODE_WRITE)?tftpClientSendWrqPacket(&c,filename,(mode&TFTP_FILE_MODE_NETASCII)?"netascii":"octet"):tftpClientSendRrqPacket(&c,filename,(mode&TFTP_FILE_MODE_NETASCII)?"netascii":"octet");CHECK(direct==ERROR_INVALID_PARAMETER);CHECK(!memcmp(&c,&ce,sizeof c));
  error_t actual=tftpClientOpenFile(&c,filename,mode);
#ifdef EXPECT_FIXED
  CHECK(actual==ERROR_INVALID_PARAMETER);CHECK(c.state==TFTP_CLIENT_STATE_CLOSED);CHECK(c.socket==NULL);CHECK(!memcmp(&c,&ce,sizeof c));CHECK(n.socketTable[0].type==SOCKET_TYPE_UNUSED);CHECK(n.socketTable[0].eventMask==0);
#else
  CHECK(actual==ERROR_WOULD_BLOCK);CHECK(c.state==((mode&TFTP_FILE_MODE_WRITE)?TFTP_CLIENT_STATE_WRQ:TFTP_CLIENT_STATE_RRQ));CHECK(c.block==((mode&TFTP_FILE_MODE_WRITE)?0:1));CHECK(c.socket==&n.socketTable[0]);CHECK(c.outPacketLen==0&&c.timestamp==0&&c.retransmitCount==0);CHECK(c.inPacketLen==0);CHECK(c.socket->eventMask==SOCKET_EVENT_RX_READY);CHECK(c.socket->event==FALSE);
#endif
  CHECK(systemTicks==0);request_error_cases++;printf("request-error mode=%u direct=%d actual=%d state=%u block=%u\n",mode,direct,actual,c.state,c.block);
 }
 printf("checks=%u request_error_cases=%u\n",checks,request_error_cases);return 0;
}
