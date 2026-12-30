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
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
extern volatile systime_t systemTicks;
static unsigned checks,null_cases,edge_cases,unsupported_cases,sparse_cases,helper_cases,public_cases;
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"check %u line %d\n",checks,__LINE__);abort();}}while(0)
static error_t send_packet(unsigned ack,TftpClientContext*c){return ack?tftpClientSendAckPacket(c):tftpClientSendDataPacket(c);}
static size_t data_size(size_t n){return n>SIZE_MAX-4?n-(SIZE_MAX-3):n+4;}
static void header(TftpClientContext*c,unsigned ack,uint16_t b){c->outPacket[0]=0;c->outPacket[1]=ack?4:3;c->outPacket[2]=(uint8_t)(b>>8);c->outPacket[3]=(uint8_t)b;}
static void null_case(unsigned ack,uint16_t block,size_t len){TftpClientContext c,e;memset(&c,0x53,sizeof c);c.socket=NULL;c.block=block;c.serverTid=69;c.outDataLen=len;memcpy(&e,&c,sizeof c);systemTicks=(systime_t)(block*100003u+ack);error_t r=send_packet(ack,&c);header(&e,ack,block);e.outPacketLen=ack?4:data_size(len);e.timestamp=systemTicks;e.retransmitCount=0;CHECK(r==ERROR_INVALID_PARAMETER);CHECK(!memcmp(&c,&e,sizeof c));null_cases++;}
static void unsupported_case(unsigned ack,uint16_t block){NetContext n,ne;Socket s,se;TftpClientContext c,e;memset(&n,0,sizeof n);memset(&s,0,sizeof s);memset(&c,0x53,sizeof c);s.netContext=&n;s.type=SOCKET_TYPE_UNUSED;c.socket=&s;c.block=block;c.serverTid=69;c.outDataLen=SIZE_MAX-3;memcpy(&ne,&n,sizeof n);memcpy(&se,&s,sizeof s);memcpy(&e,&c,sizeof c);systemTicks=0x98765432u;error_t r=send_packet(ack,&c);header(&e,ack,block);e.outPacketLen=ack?4:0;e.timestamp=systemTicks;e.retransmitCount=0;CHECK(r==ERROR_INVALID_SOCKET);CHECK(!memcmp(&c,&e,sizeof c));CHECK(!memcmp(&s,&se,sizeof s));CHECK(!memcmp(&n,&ne,sizeof n));unsupported_cases++;}
static TftpClientContext* readonly_context(void){long n=sysconf(_SC_PAGESIZE);if(n<=0||sizeof(TftpClientContext)>(size_t)n)abort();TftpClientContext*c=mmap(NULL,(size_t)n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);if(c==MAP_FAILED)abort();memset(c,0,sizeof*c);if(mprotect(c,(size_t)n,PROT_READ))abort();return c;}
int main(int argc,char**argv){
 if(argc>1){TftpClientContext c={0};const char*m=argv[1];
  if(!strcmp(m,"data-null"))send_packet(0,NULL);
  else if(!strcmp(m,"ack-null"))send_packet(1,NULL);
  else if(!strcmp(m,"data-readonly"))send_packet(0,readonly_context());
  else if(!strcmp(m,"ack-readonly"))send_packet(1,readonly_context());
  else if(!strcmp(m,"data-short")||!strcmp(m,"ack-short")){TftpClientContext*p=calloc(1,offsetof(TftpClientContext,outPacket)+3);if(!p)abort();send_packet(m[0]=='a',p);}
  else if(!strcmp(m,"data-socket")||!strcmp(m,"ack-socket")){c.socket=(Socket*)1;send_packet(m[0]=='a',&c);}
  else if(!strcmp(m,"helper-written"))socketSendTo(NULL,NULL,0,NULL,0,(size_t*)1,0);
  else if(!strcmp(m,"false-data"))CHECK(send_packet(0,&c)==NO_ERROR);
  else if(!strcmp(m,"false-ack"))CHECK(send_packet(1,&c)==NO_ERROR);
  else if(!strcmp(m,"false-data-capacity")){c.outDataLen=513;send_packet(0,&c);CHECK(c.outPacketLen<=516);}
  else if(!strcmp(m,"false-data-math")){c.outDataLen=SIZE_MAX;send_packet(0,&c);CHECK((unsigned __int128)c.outPacketLen==(unsigned __int128)SIZE_MAX+4);}
  else abort();return 71;
 }
 for(unsigned ack=0;ack<2;ack++)for(unsigned b=0;b<=65535;b++)null_case(ack,(uint16_t)b,ack?SIZE_MAX-b:b%513);
 size_t lengths[]={0,1,511,512,513,UINT_MAX,SIZE_MAX-4,SIZE_MAX-3,SIZE_MAX-2,SIZE_MAX-1,SIZE_MAX};uint16_t blocks[]={0,0x1234,65535};
 for(size_t j=0;j<sizeof lengths/sizeof*lengths;j++)for(size_t k=0;k<sizeof blocks/sizeof*blocks;k++){null_case(0,blocks[k],lengths[j]);edge_cases++;}
 uint16_t ub[]={0,1,0x1234,65535};for(unsigned ack=0;ack<2;ack++)for(unsigned k=0;k<4;k++)unsupported_case(ack,ub[k]);
 for(unsigned ack=0;ack<2;ack++){TftpClientContext sparse;sparse.block=0x5678;sparse.socket=NULL;sparse.serverTid=69;if(!ack)sparse.outDataLen=SIZE_MAX;systemTicks=0x12345678;CHECK(send_packet(ack,&sparse)==ERROR_INVALID_PARAMETER);CHECK(sparse.outPacket[0]==0&&sparse.outPacket[1]==(ack?4:3)&&sparse.outPacket[2]==0x56&&sparse.outPacket[3]==0x78&&sparse.outPacketLen==(ack?4:3)&&sparse.retransmitCount==0&&sparse.timestamp==systemTicks);sparse_cases++;}
 {size_t written=7;CHECK(socketSendTo(NULL,NULL,0,NULL,SIZE_MAX,NULL,UINT_MAX)==ERROR_INVALID_PARAMETER);helper_cases++;CHECK(socketSendTo(NULL,NULL,0,NULL,SIZE_MAX,&written,UINT_MAX)==ERROR_INVALID_PARAMETER);CHECK(written==0);helper_cases++;}
 {TftpClientContext c={0},e;size_t written=0;uint8_t b='z';c.state=TFTP_CLIENT_STATE_ACK;c.block=65535;c.outDataLen=511;c.serverTid=69;memcpy(&e,&c,sizeof c);systemTicks=0;error_t r=tftpClientWriteFile(&c,&b,1,&written,0);e.outPacket[515]='z';e.outDataLen=512;e.block=0;header(&e,0,0);e.outPacketLen=516;e.state=TFTP_CLIENT_STATE_DATA;e.timestamp=0;e.retransmitCount=0;CHECK(r==NO_ERROR);CHECK(written==1);CHECK(!memcmp(&c,&e,sizeof c));public_cases++;}
 {TftpClientContext c={0},e;size_t received=0;uint8_t b=0;c.state=TFTP_CLIENT_STATE_DATA;c.block=65535;c.inDataLen=1;c.inPacket[4]='x';c.serverTid=69;memcpy(&e,&c,sizeof c);systemTicks=0;error_t r=tftpClientReadFile(&c,&b,1,&received,0);header(&e,1,65535);e.outPacketLen=4;e.timestamp=0;e.retransmitCount=0;e.inDataPos=1;e.block=0;e.state=TFTP_CLIENT_STATE_COMPLETE;CHECK(r==NO_ERROR);CHECK(received==1&&b=='x');CHECK(!memcmp(&c,&e,sizeof c));public_cases++;}
 {TftpClientContext c={0},e;c.state=TFTP_CLIENT_STATE_ACK;c.block=3;c.serverTid=69;c.inPacketLen=123;memcpy(&e,&c,sizeof c);systemTicks=0;error_t r=tftpClientFlushFile(&c);e.block=4;header(&e,0,4);e.outPacketLen=4;e.timestamp=0;e.retransmitCount=0;e.state=TFTP_CLIENT_STATE_LAST_DATA;e.inPacketLen=0;CHECK(r==ERROR_INVALID_PARAMETER);CHECK(c.outPacket[3]==4&&c.inPacketLen==0);CHECK(!memcmp(&c,&e,sizeof c));public_cases++;}
 printf("checks=%u null_cases=%u edge_cases=%u unsupported_cases=%u sparse_cases=%u helper_cases=%u public_cases=%u\n",checks,null_cases,edge_cases,unsupported_cases,sparse_cases,helper_cases,public_cases);return 0;
}
