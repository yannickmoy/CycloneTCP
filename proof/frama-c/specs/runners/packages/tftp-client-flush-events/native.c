#define _GNU_SOURCE
#include <unistd.h>
#include <sys/mman.h>
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
extern volatile systime_t systemTicks;
static unsigned checks,flush_cases,event_cases,empty_cases,ordinary_cases;
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"check %u line %d\n",checks,__LINE__);abort();}}while(0)
static void *ro(TftpClientContext *c){long n=sysconf(_SC_PAGESIZE);CHECK(n>0&&sizeof(*c)<=(size_t)n);void*p=mmap(NULL,(size_t)n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(p!=MAP_FAILED);memcpy(p,c,sizeof(*c));CHECK(mprotect(p,(size_t)n,PROT_READ)==0);return p;}
static int active(unsigned state){return state==TFTP_CLIENT_STATE_RRQ||state==TFTP_CLIENT_STATE_WRQ||state==TFTP_CLIENT_STATE_DATA||state==TFTP_CLIENT_STATE_ACK||state==TFTP_CLIENT_STATE_LAST_DATA;}
static void empty(unsigned state,uint32_t now,uint32_t stamp){TftpClientContext c,e;Socket s={0},se;NetContext n={0},ne;memset(&c,0x53,sizeof c);s.type=SOCKET_TYPE_DGRAM;s.netContext=&n;s.timeout=UINT32_MAX;s.event=TRUE;c.socket=&s;c.state=state;c.timestamp=stamp;c.retransmitCount=TFTP_CLIENT_MAX_RETRIES;memcpy(&e,&c,sizeof c);memcpy(&se,&s,sizeof s);memcpy(&ne,&n,sizeof n);systemTicks=now;error_t r=tftpClientProcessEvents(&c);e.inPacketLen=0;se.eventMask=SOCKET_EVENT_RX_READY;se.event=FALSE;uint32_t deadline=stamp+(uint32_t)TFTP_CLIENT_TIMEOUT;int due=(uint32_t)(now-deadline)<UINT32_C(0x80000000);CHECK(r==((active(state)&&due)?ERROR_TIMEOUT:ERROR_WOULD_BLOCK));CHECK(!memcmp(&c,&e,sizeof c));CHECK(!memcmp(&s,&se,sizeof s));CHECK(!memcmp(&n,&ne,sizeof n));CHECK(systemTicks==now);empty_cases++;}
int main(int argc,char**argv){
 if(argc>1){TftpClientContext c={0};Socket s={0};NetContext n={0};const char*m=argv[1];
  if(!strcmp(m,"events-null"))tftpClientProcessEvents(NULL);
  else if(!strcmp(m,"events-readonly"))tftpClientProcessEvents(ro(&c));
  else if(!strcmp(m,"flush-invalid"))tftpClientFlushFile((TftpClientContext*)1);
  else if(!strcmp(m,"flush-ack-readonly")){c.state=TFTP_CLIENT_STATE_ACK;tftpClientFlushFile(ro(&c));}
  else if(!strcmp(m,"events-socket")){c.socket=(Socket*)1;tftpClientProcessEvents(&c);}
  else if(!strcmp(m,"false-flush-error")){c.state=TFTP_CLIENT_STATE_COMPLETE;CHECK(tftpClientFlushFile(&c)==ERROR_WRITE_FAILED);}
  else if(!strcmp(m,"false-events-frame")){c.inPacketLen=7;tftpClientProcessEvents(&c);CHECK(c.inPacketLen==7);}
  else if(!strcmp(m,"excluded-retry-send")||!strcmp(m,"excluded-flush-send")){s.type=SOCKET_TYPE_DGRAM;s.netContext=&n;c.socket=&s;c.state=TFTP_CLIENT_STATE_ACK;systemTicks=TFTP_CLIENT_TIMEOUT;if(!strcmp(m,"excluded-retry-send"))tftpClientProcessEvents(&c);else tftpClientFlushFile(&c);}
  else return 2;
  return 3;
 }
 CHECK(tftpClientFlushFile(NULL)==ERROR_INVALID_PARAMETER);
 for(unsigned st=0;st<256;st++){TftpClientContext c,e;memset(&c,0x67,sizeof c);c.state=st;c.socket=NULL;memcpy(&e,&c,sizeof c);
  if(st==TFTP_CLIENT_STATE_ACK)continue;
  error_t r=tftpClientFlushFile(&c);if(st==TFTP_CLIENT_STATE_DATA||st==TFTP_CLIENT_STATE_LAST_DATA){CHECK(r==ERROR_INVALID_PARAMETER);e.inPacketLen=0;}else CHECK(r==(st==TFTP_CLIENT_STATE_COMPLETE?NO_ERROR:ERROR_WRITE_FAILED));CHECK(!memcmp(&c,&e,sizeof c));flush_cases++;
 }
 size_t lens[]={0,1,511,512,513,SIZE_MAX-4,SIZE_MAX};
 for(unsigned block=0;block<=UINT16_MAX;block++)for(unsigned j=0;j<sizeof lens/sizeof lens[0];j++){TftpClientContext c,e;memset(&c,0x85,sizeof c);c.state=TFTP_CLIENT_STATE_ACK;c.socket=NULL;c.block=block;c.outDataLen=lens[j];memcpy(&e,&c,sizeof c);systemTicks=0xF1234567;error_t r=tftpClientFlushFile(&c);e.block=(uint16_t)(block+1);e.outPacket[0]=0;e.outPacket[1]=TFTP_OPCODE_DATA;e.outPacket[2]=(uint8_t)(e.block>>8);e.outPacket[3]=(uint8_t)e.block;e.outPacketLen=lens[j]+4;e.timestamp=systemTicks;e.retransmitCount=0;e.state=TFTP_CLIENT_STATE_LAST_DATA;e.inPacketLen=0;CHECK(r==ERROR_INVALID_PARAMETER);CHECK(!memcmp(&c,&e,sizeof c));flush_cases++;}
 for(unsigned st=0;st<256;st++){TftpClientContext c,e;memset(&c,0x97,sizeof c);c.socket=NULL;c.state=st;memcpy(&e,&c,sizeof c);CHECK(tftpClientProcessEvents(&c)==ERROR_INVALID_PARAMETER);e.inPacketLen=0;CHECK(!memcmp(&c,&e,sizeof c));event_cases++;}
 {TftpClientContext c;c.socket=NULL;CHECK(tftpClientProcessEvents(&c)==ERROR_INVALID_PARAMETER);CHECK(c.inPacketLen==0);c.state=TFTP_CLIENT_STATE_COMPLETE;CHECK(tftpClientFlushFile(&c)==NO_ERROR);}
 {TftpClientContext c={0};c.state=TFTP_CLIENT_STATE_COMPLETE;TftpClientContext*p=ro(&c);CHECK(tftpClientFlushFile(p)==NO_ERROR);CHECK(!memcmp(p,&c,sizeof c));CHECK(munmap(p,(size_t)sysconf(_SC_PAGESIZE))==0);}
 {TftpClientContext c,e;Socket s={0},se;NetContext n={0},ne;memset(&c,0x82,sizeof c);s.type=255;s.netContext=&n;c.socket=&s;memcpy(&e,&c,sizeof c);memcpy(&se,&s,sizeof s);memcpy(&ne,&n,sizeof n);CHECK(tftpClientProcessEvents(&c)==ERROR_INVALID_SOCKET);e.inPacketLen=0;CHECK(!memcmp(&c,&e,sizeof c));CHECK(!memcmp(&s,&se,sizeof s));CHECK(!memcmp(&n,&ne,sizeof n));event_cases++;}
 uint32_t values[]={0,1,TFTP_CLIENT_TIMEOUT-1,TFTP_CLIENT_TIMEOUT,UINT32_MAX,UINT32_MAX-TFTP_CLIENT_TIMEOUT,UINT32_C(0x80000000),UINT32_C(0x7FFFFFFF)};
 for(unsigned st=0;st<16;st++)for(unsigned i=0;i<sizeof values/sizeof values[0];i++)for(unsigned j=0;j<sizeof values/sizeof values[0];j++)empty(st,values[i],values[j]);
 {TftpClientContext c={0},e;char d=7;size_t count=9;c.state=TFTP_CLIENT_STATE_DATA;memcpy(&e,&c,sizeof c);CHECK(tftpClientWriteFile(&c,&d,1,&count,0)==ERROR_INVALID_PARAMETER);CHECK(count==0);CHECK(!memcmp(&c,&e,sizeof c));ordinary_cases++;c.state=TFTP_CLIENT_STATE_ACK;memcpy(&e,&c,sizeof c);CHECK(tftpClientReadFile(&c,&d,1,&count,0)==ERROR_INVALID_PARAMETER);CHECK(count==0);CHECK(!memcmp(&c,&e,sizeof c));ordinary_cases++;}
 printf("checks=%u flush=%u events=%u empty=%u ordinary=%u\n",checks,flush_cases,event_cases,empty_cases,ordinary_cases);return 0;
}
