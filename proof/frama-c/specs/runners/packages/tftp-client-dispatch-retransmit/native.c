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
static unsigned checks,ip_cases,packet_cases,retransmit_cases,ordinary_cases;
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"check %u line %d\n",checks,__LINE__);abort();}}while(0)
static void *ro(const void*c,size_t n){long page=sysconf(_SC_PAGESIZE);CHECK(page>0&&n<=(size_t)page);void*p=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(p!=MAP_FAILED);memcpy(p,c,n);CHECK(mprotect(p,(size_t)page,PROT_READ)==0);return p;}
static void same(TftpClientContext*c,const IpAddr*a,uint16_t port){TftpClientContext e;memcpy(&e,c,sizeof e);tftpClientProcessPacket(c,a,port);CHECK(!memcmp(c,&e,sizeof e));packet_cases++;}
int main(int argc,char**argv){
 if(argc>1){TftpClientContext c={0};IpAddr a={0};Socket s={0};NetContext n={0};const char*m=argv[1];
  if(!strcmp(m,"packet-null-source"))tftpClientProcessPacket(&c,NULL,0);
  else if(!strcmp(m,"packet-invalid-context"))tftpClientProcessPacket((TftpClientContext*)1,&a,0);
  else if(!strcmp(m,"ip-null-second"))ipCompAddr(&a,NULL);
  else if(!strcmp(m,"packet-readonly")){c.state=TFTP_CLIENT_STATE_RRQ;c.block=1;c.inPacketLen=4;c.inPacket[1]=TFTP_OPCODE_DATA;c.inPacket[3]=1;tftpClientProcessPacket(ro(&c,sizeof c),&a,123);}
  else if(!strcmp(m,"retransmit-null"))tftpClientRetransmitPacket(NULL);
  else if(!strcmp(m,"retransmit-socket")){c.socket=(Socket*)1;tftpClientRetransmitPacket(&c);}
  else if(!strcmp(m,"false-ip-zero"))CHECK(ipCompAddr(&a,&a)==FALSE);
  else if(!strcmp(m,"false-packet-frame")){c.inPacketLen=1;tftpClientProcessPacket(&c,&a,0);CHECK(c.inPacketLen==0);}
  else if(!strcmp(m,"false-retransmit-error"))CHECK(tftpClientRetransmitPacket(&c)==NO_ERROR);
  else if(!strcmp(m,"excluded-retransmit-send")){s.type=SOCKET_TYPE_DGRAM;s.netContext=&n;c.socket=&s;c.outPacketLen=1;tftpClientRetransmitPacket(&c);}
  else if(!strcmp(m,"excluded-events-retry")){extern volatile systime_t systemTicks;s.type=SOCKET_TYPE_DGRAM;s.netContext=&n;c.socket=&s;c.state=TFTP_CLIENT_STATE_ACK;systemTicks=TFTP_CLIENT_TIMEOUT;tftpClientProcessEvents(&c);}
  else return 2;
  return 3;
 }
 size_t sizes[]={0,1,2,3,4,15,16,17,SIZE_MAX};
 for(unsigned i=0;i<sizeof sizes/sizeof sizes[0];i++)for(unsigned j=0;j<sizeof sizes/sizeof sizes[0];j++){IpAddr a={0},b={0};a.length=sizes[i];b.length=sizes[j];int eq=a.length==b.length&&(a.length==0||a.length==4||a.length==16);CHECK(ipCompAddr(&a,&b)==eq);ip_cases++;}
 for(unsigned i=0;i<sizeof sizes/sizeof sizes[0];i++)if(sizes[i]!=0&&sizes[i]!=4&&sizes[i]!=16){IpAddr a;a.length=sizes[i];CHECK(ipCompAddr(&a,NULL)==FALSE);ip_cases++;TftpClientContext c,e;memset(&c,0x6A,sizeof c);memcpy(&e,&c,sizeof c);same(&c,&a,0);CHECK(!memcmp(&c,&e,sizeof c));}
 for(unsigned byte=0;byte<16;byte++)for(unsigned v=0;v<256;v++){IpAddr a={0},b={0};a.length=b.length=16;b.ipv6Addr.b[byte]=v;CHECK(ipCompAddr(&a,&b)==(v==0));ip_cases++;}
 for(unsigned v=0;v<256;v++){IpAddr a={0},b={0};a.length=b.length=4;b.ipv4Addr=v;CHECK(ipCompAddr(&a,&b)==(v==0));ip_cases++;}
 for(unsigned op=0;op<=UINT16_MAX;op++){TftpClientContext c;IpAddr a={0};memset(&c,0x74,sizeof c);c.serverIpAddr.length=0;c.inPacketLen=2;c.inPacket[0]=op>>8;c.inPacket[1]=op;same(&c,&a,123);}
 {TftpClientContext c;IpAddr a={0};c.serverIpAddr.length=0;c.inPacketLen=0;tftpClientProcessPacket(&c,&a,0);CHECK(c.inPacketLen==0);c.inPacketLen=1;tftpClientProcessPacket(&c,&a,0);CHECK(c.inPacketLen==1);packet_cases+=2;}
 {TftpClientContext c={0};IpAddr a={0};c.inPacketLen=SIZE_MAX;c.inPacket[0]=255;c.inPacket[1]=255;same(&c,&a,0);TftpClientContext*p=ro(&c,sizeof c);tftpClientProcessPacket(p,&a,0);CHECK(!memcmp(p,&c,sizeof c));CHECK(munmap(p,(size_t)sysconf(_SC_PAGESIZE))==0);packet_cases++;}
 for(unsigned st=0;st<256;st++)for(unsigned j=0;j<sizeof sizes/sizeof sizes[0];j++){TftpClientContext c,e;memset(&c,0x91,sizeof c);c.state=st;c.serverPort=69;c.serverTid=123;c.socket=NULL;c.outPacketLen=sizes[j];memcpy(&e,&c,sizeof c);CHECK(tftpClientRetransmitPacket(&c)==ERROR_INVALID_PARAMETER);CHECK(!memcmp(&c,&e,sizeof c));retransmit_cases++;}
 {TftpClientContext c;c.state=TFTP_CLIENT_STATE_RRQ;c.serverPort=69;c.socket=NULL;c.outPacketLen=SIZE_MAX;CHECK(tftpClientRetransmitPacket(&c)==ERROR_INVALID_PARAMETER);c.state=TFTP_CLIENT_STATE_ACK;c.serverTid=123;CHECK(tftpClientRetransmitPacket(&c)==ERROR_INVALID_PARAMETER);retransmit_cases+=2;}
 {TftpClientContext c={0};TftpClientContext*p=ro(&c,sizeof c);CHECK(tftpClientRetransmitPacket(p)==ERROR_INVALID_PARAMETER);CHECK(!memcmp(p,&c,sizeof c));CHECK(munmap(p,(size_t)sysconf(_SC_PAGESIZE))==0);retransmit_cases++;}
 {TftpClientContext c={0},e;Socket s={0},se;NetContext n={0},ne;s.type=255;s.netContext=&n;c.socket=&s;memcpy(&e,&c,sizeof c);memcpy(&se,&s,sizeof s);memcpy(&ne,&n,sizeof n);CHECK(tftpClientRetransmitPacket(&c)==ERROR_INVALID_SOCKET);CHECK(!memcmp(&c,&e,sizeof c));CHECK(!memcmp(&s,&se,sizeof s));CHECK(!memcmp(&n,&ne,sizeof n));retransmit_cases++;}
 for(unsigned op=3;op<=5;op++){TftpClientContext c={0},e;IpAddr a={0};c.inPacketLen=4;c.inPacket[1]=op;c.block=1;c.inPacket[3]=1;c.state=op==TFTP_OPCODE_ACK?TFTP_CLIENT_STATE_WRQ:TFTP_CLIENT_STATE_RRQ;c.inDataLen=7;c.inDataPos=9;c.outDataLen=11;memcpy(&e,&c,sizeof c);if(op==TFTP_OPCODE_DATA){e.state=TFTP_CLIENT_STATE_DATA;e.serverTid=123;e.inDataLen=0;e.inDataPos=0;}else if(op==TFTP_OPCODE_ACK){e.state=TFTP_CLIENT_STATE_ACK;e.serverTid=123;e.outDataLen=0;}else e.state=TFTP_CLIENT_STATE_ERROR;tftpClientProcessPacket(&c,&a,123);CHECK(!memcmp(&c,&e,sizeof c));ordinary_cases++;}
 {TftpClientContext c={0},e;TftpDataPacket p={0};c.state=TFTP_CLIENT_STATE_ACK;c.block=1;c.serverTid=123;memcpy(&e,&c,sizeof c);tftpClientProcessDataPacket(&c,123,&p,sizeof p);CHECK(!memcmp(&c,&e,sizeof c));ordinary_cases++;}
 printf("checks=%u ip=%u packet=%u retransmit=%u ordinary=%u\n",checks,ip_cases,packet_cases,retransmit_cases,ordinary_cases);return 0;
}
