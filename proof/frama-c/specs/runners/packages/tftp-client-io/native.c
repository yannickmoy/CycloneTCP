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
static unsigned checks,write_cases,read_cases,alias_cases,error_cases,sparse_cases,helper_cases;
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"check %u line %d\n",checks,__LINE__);abort();}}while(0)
static void header(TftpClientContext*c,unsigned opcode,uint16_t b){c->outPacket[0]=0;c->outPacket[1]=opcode;c->outPacket[2]=(uint8_t)(b>>8);c->outPacket[3]=(uint8_t)b;c->outPacketLen=4;c->timestamp=systemTicks;c->retransmitCount=0;}
static void *readonly(size_t size){long n=sysconf(_SC_PAGESIZE);CHECK(n>0&&size<=(size_t)n);void*p=mmap(NULL,(size_t)n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(p!=MAP_FAILED);memset(p,0,size);CHECK(mprotect(p,(size_t)n,PROT_READ)==0);return p;}
static void writes(size_t start,size_t n,unsigned alias){TftpClientContext c,e;unsigned char d[512];memset(d,0x71,sizeof d);memset(&c,0x53,sizeof c);c.state=TFTP_CLIENT_STATE_ACK;c.outDataLen=start;memcpy(&e,&c,sizeof c);size_t w=999;error_t r=tftpClientWriteFile(&c,d,n,alias?&c.outDataLen:&w,UINT_MAX);memcpy(e.outPacket+4+start,d,n);e.outDataLen=alias?n:start+n;CHECK(r==NO_ERROR);CHECK(alias?c.outDataLen==n:w==n);CHECK(!memcmp(&c,&e,sizeof c));CHECK(d[0]==0x71&&d[511]==0x71);write_cases++;if(alias)alias_cases++;}
static void reads(size_t start,size_t n){TftpClientContext c,e;unsigned char d[513],expected[513];memset(d,0xA7,sizeof d);memcpy(expected,d,sizeof d);memset(&c,0x53,sizeof c);c.state=TFTP_CLIENT_STATE_DATA;c.inDataPos=start;c.inDataLen=512;c.socket=NULL;c.serverTid=19;c.block=65535;memcpy(&e,&c,sizeof c);size_t count=999;error_t r=tftpClientReadFile(&c,d,n,&count,UINT_MAX);memcpy(expected,c.inPacket+4+start,n);e.inDataPos=start+n;if(n&&e.inDataPos==512){header(&e,4,65535);e.block=0;e.state=TFTP_CLIENT_STATE_ACK;}CHECK(r==NO_ERROR);CHECK(count==n);CHECK(!memcmp(&c,&e,sizeof c));CHECK(!memcmp(d,expected,sizeof d));read_cases++;}
int main(int argc,char**argv){
 if(argc>1){TftpClientContext c={0};size_t count=7;char d[2]={1,2};const char*m=argv[1];
  if(!strcmp(m,"write-count-readonly"))tftpClientWriteFile(&c,NULL,0,readonly(sizeof(size_t)),0);
  else if(!strcmp(m,"read-count-readonly"))tftpClientReadFile(&c,d,0,readonly(sizeof(size_t)),0);
  else if(!strcmp(m,"write-short")){char*s=malloc(1);CHECK(s);*s=7;c.state=TFTP_CLIENT_STATE_ACK;tftpClientWriteFile(&c,s,2,&count,0);}
  else if(!strcmp(m,"read-short")){char*s=malloc(1);CHECK(s);c.state=TFTP_CLIENT_STATE_DATA;c.inDataLen=3;tftpClientReadFile(&c,s,2,&count,0);}
  else if(!strcmp(m,"write-overlap")){c.state=TFTP_CLIENT_STATE_ACK;tftpClientWriteFile(&c,c.outPacket+5,10,&count,0);}
  else if(!strcmp(m,"read-overlap")){c.state=TFTP_CLIENT_STATE_DATA;c.inDataLen=20;tftpClientReadFile(&c,c.inPacket+5,10,&count,0);}
  else if(!strcmp(m,"write-socket")){c.state=TFTP_CLIENT_STATE_DATA;c.socket=(Socket*)1;tftpClientWriteFile(&c,d,1,&count,0);}
  else if(!strcmp(m,"read-socket")){c.state=TFTP_CLIENT_STATE_ACK;c.socket=(Socket*)1;tftpClientReadFile(&c,d,1,&count,0);}
  else if(!strcmp(m,"false-read-bound")){c.state=TFTP_CLIENT_STATE_DATA;c.inDataLen=8;tftpClientReadFile(&c,d,2,&c.inDataPos,0);CHECK(c.inDataPos<=2);}
  else if(!strcmp(m,"false-write-error")){c.state=TFTP_CLIENT_STATE_ACK;c.outDataLen=511;CHECK(tftpClientWriteFile(&c,d,1,&count,0)==ERROR_INVALID_PARAMETER);}
  else if(!strcmp(m,"false-read-null-zero"))CHECK(tftpClientReadFile(&c,NULL,0,&count,0)==NO_ERROR);
  else abort();return 71;
 }
 systemTicks=0xE1234567;
 for(size_t start=0;start<512;start++)for(size_t n=0;n<512-start;n++){writes(start,n,0);reads(start,n);}
 for(size_t start=0;start<512;start+=17){writes(start,1,1);reads(start,512-start);}
 {TftpClientContext c,e;char d[513];memset(d,0x71,sizeof d);size_t vals[]={512,513,SIZE_MAX-3,SIZE_MAX};for(unsigned k=0;k<4;k++){memset(&c,0x53,sizeof c);c.state=TFTP_CLIENT_STATE_ACK;c.socket=NULL;c.serverTid=19;c.outDataLen=vals[k];c.block=65535;memcpy(&e,&c,sizeof c);size_t w=9;CHECK(tftpClientWriteFile(&c,d,1,&w,0)==ERROR_INVALID_PARAMETER);header(&e,3,0);e.outPacketLen=(size_t)(vals[k]+4);e.block=0;e.state=TFTP_CLIENT_STATE_DATA;e.inPacketLen=0;CHECK(w==0);CHECK(!memcmp(&c,&e,sizeof c));error_cases++;}}
 {TftpClientContext c,e;char d[513];memset(d,0x71,sizeof d);memset(&c,0x53,sizeof c);c.state=TFTP_CLIENT_STATE_ACK;c.socket=NULL;c.serverTid=19;c.outDataLen=511;c.block=65535;memcpy(&e,&c,sizeof c);size_t w=9;CHECK(tftpClientWriteFile(&c,d,1,&w,0)==NO_ERROR);e.outPacket[515]=0x71;header(&e,3,0);e.outPacketLen=516;e.outDataLen=512;e.block=0;e.state=TFTP_CLIENT_STATE_DATA;CHECK(w==1);CHECK(!memcmp(&c,&e,sizeof c));error_cases++;}
 {TftpClientContext c,e;char d[2]={11,22};memset(&c,0x53,sizeof c);c.state=TFTP_CLIENT_STATE_DATA;c.inDataLen=8;memcpy(&e,&c,sizeof c);CHECK(tftpClientReadFile(&c,d,2,&c.inDataPos,0)==NO_ERROR);e.inDataPos=4;CHECK(!memcmp(&c,&e,sizeof c));CHECK(d[0]==0x53&&d[1]==0x53);alias_cases++;}
 {TftpClientContext c,e;char d=11;memset(&c,0x53,sizeof c);c.state=TFTP_CLIENT_STATE_DATA;c.inDataPos=0;c.inDataLen=8;c.socket=NULL;c.serverTid=19;c.block=65535;memcpy(&e,&c,sizeof c);CHECK(tftpClientReadFile(&c,&d,2,&c.inDataLen,0)==ERROR_END_OF_STREAM);e.inDataLen=0;header(&e,4,65535);e.block=0;e.state=TFTP_CLIENT_STATE_COMPLETE;CHECK(!memcmp(&c,&e,sizeof c));CHECK(d==11);alias_cases++;}
 {TftpClientContext c;char d;size_t n=7;CHECK(tftpClientWriteFile(NULL,NULL,SIZE_MAX,&n,0)==ERROR_INVALID_PARAMETER&&n==7);CHECK(tftpClientWriteFile(&c,NULL,1,&n,0)==ERROR_INVALID_PARAMETER&&n==7);CHECK(tftpClientReadFile(NULL,&d,0,&n,0)==ERROR_INVALID_PARAMETER&&n==7);CHECK(tftpClientReadFile(&c,NULL,0,&n,0)==ERROR_INVALID_PARAMETER&&n==7);CHECK(tftpClientReadFile(&c,&d,0,NULL,0)==ERROR_INVALID_PARAMETER);sparse_cases+=5;}
 {TftpClientContext*c=readonly(sizeof *c),e;char d;size_t n=7;memcpy(&e,c,sizeof e);CHECK(tftpClientWriteFile(c,NULL,0,&n,UINT_MAX)==NO_ERROR&&n==0);CHECK(tftpClientReadFile(c,&d,0,&n,UINT_MAX)==NO_ERROR&&n==0);CHECK(!memcmp(c,&e,sizeof e));sparse_cases+=2;}
 {TftpClientContext c;char d;size_t n;c.state=TFTP_CLIENT_STATE_CLOSED;CHECK(tftpClientWriteFile(&c,&d,SIZE_MAX,&n,0)==ERROR_WRITE_FAILED&&n==0);CHECK(tftpClientReadFile(&c,&d,SIZE_MAX,&n,0)==ERROR_READ_FAILED&&n==0);c.state=TFTP_CLIENT_STATE_COMPLETE;CHECK(tftpClientReadFile(&c,&d,SIZE_MAX,&n,0)==ERROR_END_OF_STREAM&&n==0);sparse_cases+=3;}
 for(unsigned read=0;read<2;read++){NetContext net={0},ne;Socket s={0},se;TftpClientContext c,e;char d;size_t n=7;s.type=SOCKET_TYPE_UNUSED;s.netContext=&net;memset(&c,0x53,sizeof c);c.socket=&s;c.state=read?TFTP_CLIENT_STATE_ACK:TFTP_CLIENT_STATE_DATA;memcpy(&e,&c,sizeof c);memcpy(&ne,&net,sizeof net);memcpy(&se,&s,sizeof s);error_t r=read?tftpClientReadFile(&c,&d,1,&n,0):tftpClientWriteFile(&c,&d,1,&n,0);e.inPacketLen=0;CHECK(r==ERROR_INVALID_SOCKET&&n==0);CHECK(!memcmp(&c,&e,sizeof c));CHECK(!memcmp(&net,&ne,sizeof net));CHECK(!memcmp(&s,&se,sizeof s));helper_cases++;}
 {TftpClientContext c;c.socket=NULL;CHECK(tftpClientProcessEvents(&c)==ERROR_INVALID_PARAMETER&&c.inPacketLen==0);size_t n=7;CHECK(socketReceiveFrom(NULL,NULL,NULL,NULL,SIZE_MAX,&n,UINT_MAX)==ERROR_INVALID_PARAMETER&&n==0);helper_cases+=2;}
 printf("checks=%u write_cases=%u read_cases=%u alias_cases=%u error_cases=%u sparse_cases=%u helper_cases=%u\n",checks,write_cases,read_cases,alias_cases,error_cases,sparse_cases,helper_cases);return 0;
}
