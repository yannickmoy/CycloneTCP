#define _GNU_SOURCE
#include <unistd.h>
#include <sys/mman.h>
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
#include "core/net.h"
#include "tftp/tftp_client_misc.h"
extern volatile systime_t systemTicks;
static unsigned checks,error_cases,rejected_cases,unsupported_cases,alias_cases,data_cases,edge_cases,sparse_cases,public_cases,helper_cases;
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"check %u line %d\n",checks,__LINE__);abort();}}while(0)
static void header(TftpClientContext*c,uint16_t code){c->outPacket[0]=0;c->outPacket[1]=5;c->outPacket[2]=(uint8_t)(code>>8);c->outPacket[3]=(uint8_t)code;}
static void error_case(uint16_t code,size_t len){TftpClientContext c,e;char msg[512];memset(msg,'x',len);msg[len]=0;memset(&c,0x53,sizeof c);c.socket=NULL;c.serverTid=19;memcpy(&e,&c,sizeof c);systemTicks=(systime_t)(code*100003u);error_t r=tftpClientSendErrorPacket(&c,code,msg);header(&e,code);memcpy(e.outPacket+4,msg,len+1);e.outPacketLen=len+5;e.timestamp=systemTicks;e.retransmitCount=0;CHECK(r==ERROR_INVALID_PARAMETER);CHECK(!memcmp(&c,&e,sizeof c));error_cases++;}
static void data_case(unsigned ack,unsigned match,uint16_t b,size_t len){TftpClientContext c,e;TftpDataPacket p;memset(&c,0x53,sizeof c);c.state=ack?TFTP_CLIENT_STATE_ACK:TFTP_CLIENT_STATE_RRQ;c.block=b;c.serverTid=ack?19:31;c.socket=NULL;c.outPacketLen=SIZE_MAX;p.block=htons((uint16_t)(b+!match));memcpy(&e,&c,sizeof c);tftpClientProcessDataPacket(&c,19,&p,len);if(match){e.state=TFTP_CLIENT_STATE_DATA;e.inDataLen=len-4;e.inDataPos=0;if(!ack)e.serverTid=19;}CHECK(!memcmp(&c,&e,sizeof c));data_cases++;}
static TftpClientContext* readonly_context(unsigned retry){long n=sysconf(_SC_PAGESIZE);if(n<=0||sizeof(TftpClientContext)>(size_t)n)abort();TftpClientContext*c=mmap(NULL,(size_t)n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);if(c==MAP_FAILED)abort();memset(c,0,sizeof*c);if(retry){c->state=TFTP_CLIENT_STATE_ACK;c->block=1;c->serverTid=19;c->outPacketLen=SIZE_MAX;}if(mprotect(c,(size_t)n,PROT_READ))abort();return c;}
static TftpClientContext* readonly_rrq(void){long n=sysconf(_SC_PAGESIZE);if(n<=0||sizeof(TftpClientContext)>(size_t)n)abort();TftpClientContext*c=mmap(NULL,(size_t)n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);if(c==MAP_FAILED)abort();memset(c,0,sizeof*c);c->state=TFTP_CLIENT_STATE_RRQ;if(mprotect(c,(size_t)n,PROT_READ))abort();return c;}
int main(int argc,char**argv){
 if(argc>1){TftpClientContext c={0};TftpDataPacket p={0};const char*m=argv[1];
  if(!strcmp(m,"error-null"))tftpClientSendErrorPacket(NULL,0,"x");
  else if(!strcmp(m,"error-string-null"))tftpClientSendErrorPacket(&c,0,NULL);
  else if(!strcmp(m,"error-string-short")){char*s=malloc(1);if(!s)abort();*s='x';tftpClientSendErrorPacket(&c,0,s);}
  else if(!strcmp(m,"error-readonly"))tftpClientSendErrorPacket(readonly_context(0),0,"x");
  else if(!strcmp(m,"error-overlap")){strcpy((char*)c.outPacket+5,"abcdefghij");tftpClientSendErrorPacket(&c,0,(char*)c.outPacket+5);}
  else if(!strcmp(m,"error-socket")){c.socket=(Socket*)1;tftpClientSendErrorPacket(&c,0,"x");}
  else if(!strcmp(m,"data-null"))tftpClientProcessDataPacket(NULL,0,&p,4);
  else if(!strcmp(m,"data-packet-null")){c.state=TFTP_CLIENT_STATE_RRQ;tftpClientProcessDataPacket(&c,0,NULL,4);}
  else if(!strcmp(m,"data-readonly"))tftpClientProcessDataPacket(readonly_rrq(),19,&p,4);
  else if(!strcmp(m,"data-short-block")){TftpDataPacket*q=calloc(1,3);if(!q)abort();c.state=TFTP_CLIENT_STATE_RRQ;tftpClientProcessDataPacket(&c,0,q,4);}
  else if(!strcmp(m,"data-socket")){c.state=TFTP_CLIENT_STATE_ACK;c.block=1;c.socket=(Socket*)1;tftpClientProcessDataPacket(&c,0,&p,4);}
  else if(!strcmp(m,"false-error"))CHECK(tftpClientSendErrorPacket(&c,0,"")==NO_ERROR);
  else if(!strcmp(m,"false-data-length")){c.state=TFTP_CLIENT_STATE_RRQ;tftpClientProcessDataPacket(&c,0,&p,SIZE_MAX);CHECK(c.inDataLen<=512);}
  else if(!strcmp(m,"false-data-tid")){c.state=TFTP_CLIENT_STATE_RRQ;tftpClientProcessDataPacket(&c,19,&p,4);CHECK(c.serverTid==0);}
  else if(!strcmp(m,"false-error-alias-length")){strcpy((char*)c.outPacket,"abcd");tftpClientSendErrorPacket(&c,0,(char*)c.outPacket);CHECK(c.outPacketLen==9);}
  else abort();return 71;
 }
 for(unsigned code=0;code<=65535;code++)error_case((uint16_t)code,code%512);
 {char msg[1025];TftpClientContext*c=readonly_context(0),e;memcpy(&e,c,sizeof e);size_t lens[]={512,513,1024};for(unsigned k=0;k<3;k++){memset(msg,'x',lens[k]);msg[lens[k]]=0;CHECK(tftpClientSendErrorPacket(NULL,65535,msg)==ERROR_INVALID_PARAMETER);rejected_cases++;CHECK(tftpClientSendErrorPacket(c,65535,msg)==ERROR_INVALID_PARAMETER);rejected_cases++;}CHECK(!memcmp(c,&e,sizeof e));}
 for(unsigned k=0;k<4;k++){NetContext n={0},ne;Socket s={0},se;TftpClientContext c,e;memset(&c,0x53,sizeof c);s.netContext=&n;s.type=SOCKET_TYPE_UNUSED;c.socket=&s;c.serverTid=19;memcpy(&e,&c,sizeof c);memcpy(&se,&s,sizeof s);memcpy(&ne,&n,sizeof n);systemTicks=0x12345678;error_t r=tftpClientSendErrorPacket(&c,(uint16_t)(k*21845),"err");header(&e,(uint16_t)(k*21845));memcpy(e.outPacket+4,"err",4);e.outPacketLen=8;e.timestamp=systemTicks;e.retransmitCount=0;CHECK(r==ERROR_INVALID_SOCKET);CHECK(!memcmp(&c,&e,sizeof c));CHECK(!memcmp(&s,&se,sizeof s));CHECK(!memcmp(&n,&ne,sizeof n));unsupported_cases++;}
 for(unsigned offset=0;offset<=2;offset+=2){TftpClientContext c={0},e;strcpy((char*)c.outPacket+offset,"abcd");memcpy(&e,&c,sizeof c);systemTicks=7;error_t r=tftpClientSendErrorPacket(&c,0,(char*)c.outPacket+offset);header(&e,0);e.outPacket[4]=0;e.outPacketLen=5;e.timestamp=7;e.retransmitCount=0;CHECK(r==ERROR_INVALID_PARAMETER);CHECK(!memcmp(&c,&e,sizeof c));alias_cases++;}
 for(unsigned ack=0;ack<2;ack++)for(unsigned match=0;match<2;match++)for(unsigned b=0;b<=65535;b++)data_case(ack,match,(uint16_t)b,(size_t)b+4);
 {size_t lens[]={4,5,516,SIZE_MAX};for(unsigned ack=0;ack<2;ack++)for(unsigned k=0;k<4;k++){data_case(ack,1,65535,lens[k]);edge_cases++;}}
 for(size_t len=0;len<4;len++){systemTicks=123;tftpClientProcessDataPacket(NULL,0,NULL,len);CHECK(systemTicks==123);sparse_cases++;}
 {TftpClientContext c;c.state=TFTP_CLIENT_STATE_CLOSED;tftpClientProcessDataPacket(&c,0,NULL,SIZE_MAX);CHECK(c.state==TFTP_CLIENT_STATE_CLOSED);sparse_cases++;}
 {TftpClientContext c;c.state=TFTP_CLIENT_STATE_ACK;c.serverTid=19;tftpClientProcessDataPacket(&c,20,NULL,SIZE_MAX);CHECK(c.state==TFTP_CLIENT_STATE_ACK);sparse_cases++;}
 for(unsigned retry=0;retry<2;retry++){TftpClientContext*c=readonly_context(retry),e;TftpDataPacket p={0};memcpy(&e,c,sizeof e);tftpClientProcessDataPacket(c,19,retry?&p:NULL,SIZE_MAX);CHECK(!memcmp(c,&e,sizeof e));sparse_cases++;}
 {TftpClientContext c,e;memset(&c,0x53,sizeof c);c.state=TFTP_CLIENT_STATE_RRQ;c.block=htons(7);_Static_assert(offsetof(TftpClientContext,block)>=offsetof(TftpDataPacket,block),"enclosing context alias offset");TftpDataPacket*p=(TftpDataPacket*)((unsigned char*)&c+offsetof(TftpClientContext,block)-offsetof(TftpDataPacket,block));memcpy(&e,&c,sizeof c);tftpClientProcessDataPacket(&c,19,p,4);/* Host block is htons(7), so wire read differs except a byte-symmetric value. */CHECK(!memcmp(&c,&e,sizeof c));alias_cases++;}
 for(unsigned mode=0;mode<3;mode++){TftpClientContext c={0},e;IpAddr a={0};c.state=mode==1?TFTP_CLIENT_STATE_ACK:TFTP_CLIENT_STATE_RRQ;c.block=7;c.serverTid=19;c.inPacketLen=4;c.inPacket[1]=3;c.inPacket[3]=mode==1?6:7;if(mode==2)a.length=99;memcpy(&e,&c,sizeof c);tftpClientProcessPacket(&c,&a,19);if(mode==0){e.state=TFTP_CLIENT_STATE_DATA;e.serverTid=19;e.inDataLen=0;e.inDataPos=0;}CHECK(!memcmp(&c,&e,sizeof c));public_cases++;}
 {size_t written=7;CHECK(socketSendTo(NULL,NULL,0,NULL,SIZE_MAX,NULL,UINT_MAX)==ERROR_INVALID_PARAMETER);helper_cases++;CHECK(socketSendTo(NULL,NULL,0,NULL,SIZE_MAX,&written,UINT_MAX)==ERROR_INVALID_PARAMETER);CHECK(written==0);helper_cases++;}
 printf("checks=%u error_cases=%u rejected_cases=%u unsupported_cases=%u alias_cases=%u data_cases=%u edge_cases=%u sparse_cases=%u public_cases=%u helper_cases=%u\n",checks,error_cases,rejected_cases,unsupported_cases,alias_cases,data_cases,edge_cases,sparse_cases,public_cases,helper_cases);return 0;
}
