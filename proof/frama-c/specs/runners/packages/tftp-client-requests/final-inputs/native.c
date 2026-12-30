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
static unsigned checks,accepted,rejected,public_errors;
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"check %u line %d\n",checks,__LINE__);abort();}}while(0)
static TftpClientContext *readonly_context(void){long p=sysconf(_SC_PAGESIZE);CHECK(p>0&&sizeof(TftpClientContext)<=(size_t)p);TftpClientContext *c=mmap(NULL,(size_t)p,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(c!=MAP_FAILED);memset(c,0,sizeof *c);CHECK(mprotect(c,(size_t)p,PROT_READ)==0);return c;}
static error_t request(unsigned wr,TftpClientContext*c,const char *f,const char*m){return wr?tftpClientSendWrqPacket(c,f,m):tftpClientSendRrqPacket(c,f,m);}
int main(int argc,char **argv){TftpClientContext c,expected;char f[515],m[514];
 if(argc>1){memset(&c,0,sizeof c);c.serverPort=69;
  if(!strcmp(argv[1],"rrq-null-name"))request(0,&c,NULL,"");
  else if(!strcmp(argv[1],"wrq-null-mode"))request(1,&c,"",NULL);
  else if(!strcmp(argv[1],"rrq-null-context"))request(0,NULL,"","");
  else if(!strcmp(argv[1],"wrq-readonly"))request(1,readonly_context(),"","");
  else if(!strcmp(argv[1],"rrq-socket")){c.socket=(Socket*)1;request(0,&c,"","");}
  else if(!strcmp(argv[1],"wrq-socket")){c.socket=(Socket*)1;request(1,&c,"","");}
  else if(!strcmp(argv[1],"rrq-short-string")){char *s=malloc(1);CHECK(s);s[0]='x';request(0,&c,s,"");}
  else if(!strcmp(argv[1],"wrq-overlap")){strcpy((char*)c.outPacket+4,"abc");request(1,&c,(char*)c.outPacket+4,"o");}
  else if(!strcmp(argv[1],"false-rrq"))CHECK(request(0,&c,"","")==NO_ERROR);
  else if(!strcmp(argv[1],"false-wrq"))CHECK(request(1,&c,"","")==NO_ERROR);
  else abort();return 71;
 }
 for(unsigned wr=0;wr<2;wr++)for(size_t fl=0;fl<=514;fl++)for(size_t ml=0;ml<=8;ml++){
  memset(f,'F',fl);f[fl]=0;memset(m,'M',ml);m[ml]=0;
  memset(&c,0x53,sizeof c);c.socket=NULL;c.serverPort=(uint16_t)(fl*127+ml);memcpy(&expected,&c,sizeof c);systemTicks=(systime_t)(fl*1000003u+ml);
  error_t e=request(wr,&c,f,m);CHECK(e==ERROR_INVALID_PARAMETER);
  if(fl+ml>512){rejected++;CHECK(!memcmp(&c,&expected,sizeof c));CHECK(request(wr,NULL,f,m)==ERROR_INVALID_PARAMETER);CHECK(request(wr,(TftpClientContext*)1,f,m)==ERROR_INVALID_PARAMETER);}
  else{accepted++;expected.outPacket[0]=0;expected.outPacket[1]=wr?2:1;memcpy(expected.outPacket+2,f,fl+1);memcpy(expected.outPacket+3+fl,m,ml+1);expected.outPacketLen=fl+ml+4;expected.timestamp=systemTicks;expected.retransmitCount=0;CHECK(!memcmp(&c,&expected,sizeof c));CHECK(c.outPacketLen<=sizeof c.outPacket);}
  CHECK(strlen(f)==fl&&strlen(m)==ml);
 }
 /* Empty filename with long mode; read-only context is genuinely unused. */
 memset(m,'x',513);m[513]=0;
 for(unsigned wr=0;wr<2;wr++){TftpClientContext *ro=readonly_context();CHECK(request(wr,ro,"",m)==ERROR_INVALID_PARAMETER);CHECK(munmap(ro,(size_t)sysconf(_SC_PAGESIZE))==0);}
 /* Inputs may alias each other; only output/input overlap is excluded. */
 for(unsigned wr=0;wr<2;wr++){memset(&c,0,sizeof c);strcpy(f,"same");CHECK(request(wr,&c,f,f)==ERROR_INVALID_PARAMETER);CHECK(!memcmp(c.outPacket+2,"same\0same\0",10));CHECK(c.outPacketLen==12);}
 /* Sparse context: only actually read send fields initialized. */
 {TftpClientContext sparse;sparse.socket=NULL;sparse.serverPort=69;CHECK(request(0,&sparse,"a","b")==ERROR_INVALID_PARAMETER);CHECK(sparse.outPacketLen==6&&sparse.retransmitCount==0);}
 /* Admitted by final entry requirements, outside stable-copy guarantees; no overlapping strcpy
    access: opcode zeroes source[0] before the actual copy reads one NUL byte.
    Cached original length remains three. No general alias theorem follows. */
 for(unsigned wr=0;wr<2;wr++){
  memset(&c,0x61,sizeof c);c.socket=NULL;c.serverPort=69;memcpy(c.outPacket,"abc",4);memcpy(&expected,&c,sizeof c);systemTicks=UINT32_MAX;
  expected.outPacket[0]=0;expected.outPacket[1]=wr?2:1;expected.outPacket[2]=0;expected.outPacket[6]='o';expected.outPacket[7]=0;expected.outPacketLen=8;expected.timestamp=UINT32_MAX;expected.retransmitCount=0;
  CHECK(request(wr,&c,(char*)c.outPacket,"o")==ERROR_INVALID_PARAMETER);CHECK(!memcmp(&c,&expected,sizeof c));CHECK(c.outPacketLen==8);CHECK(strlen((char*)c.outPacket)==0);
 }
 /* Actual ordinary OpenFile reaches the target rejection. Its already reported
    ignored-error defect is retained on this original private source snapshot. */
 memset(f,'x',513);f[513]=0;
 for(unsigned mode=0;mode<4;mode++){systemTicks=0;NetContext n={0};memset(&c,0,sizeof c);c.netContext=&n;error_t e=tftpClientOpenFile(&c,f,mode);CHECK(e==ERROR_WOULD_BLOCK);CHECK(c.state==((mode&TFTP_FILE_MODE_WRITE)?TFTP_CLIENT_STATE_WRQ:TFTP_CLIENT_STATE_RRQ));CHECK(c.outPacketLen==0&&c.timestamp==0&&c.retransmitCount==0);public_errors++;}
 printf("checks=%u accepted=%u rejected=%u public_ignored_errors=%u prefix_alias_cases=2\n",checks,accepted,rejected,public_errors);return 0;
}
