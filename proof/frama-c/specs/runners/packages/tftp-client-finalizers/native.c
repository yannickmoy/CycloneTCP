#define _GNU_SOURCE
#include <unistd.h>
#include <sys/mman.h>
#include <stddef.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
#include "core/net-unit.c"
static unsigned checks;
#define CHECK(x) do { checks++; if(!(x)) { fprintf(stderr,"check %u line %d\n",checks,__LINE__); abort(); } }while(0)
static TftpClientContext *readonly_context(void) {
 long page=sysconf(_SC_PAGESIZE);CHECK(page>0 && sizeof(TftpClientContext)<=(size_t)page);
 TftpClientContext *c=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(c!=MAP_FAILED);memset(c,0,sizeof *c);CHECK(mprotect(c,(size_t)page,PROT_READ)==0);return c;
}
int main(int argc,char **argv) {
 TftpClientContext c,expect;NetContext n={0},ne;Socket s,se;
 if(argc>1) {
  if(!strcmp(argv[1],"deinit-invalid"))tftpClientDeinit((TftpClientContext *)1);
  else if(!strcmp(argv[1],"file-invalid"))tftpClientCloseFile((TftpClientContext *)1);
  else if(!strcmp(argv[1],"deinit-readonly"))tftpClientDeinit(readonly_context());
  else if(!strcmp(argv[1],"file-readonly"))tftpClientCloseFile(readonly_context());
  else if(!strcmp(argv[1],"deinit-socket")){c.socket=(Socket *)1;tftpClientDeinit(&c);}
  else if(!strcmp(argv[1],"file-socket")){c.socket=(Socket *)1;tftpClientCloseFile(&c);}
  else if(!strcmp(argv[1],"deinit-network")){memset(&s,0,sizeof s);s.type=SOCKET_TYPE_UNUSED;c.socket=&s;tftpClientDeinit(&c);}
  else if(!strcmp(argv[1],"file-network")){memset(&s,0,sizeof s);s.type=SOCKET_TYPE_UNUSED;c.socket=&s;tftpClientCloseFile(&c);}
  else if(!strcmp(argv[1],"false-clear")){memset(&c,0x65,sizeof c);c.socket=NULL;tftpClientDeinit(&c);CHECK(((unsigned char *)&c)[sizeof(c)-1]==0x65);}
  else if(!strcmp(argv[1],"false-state")){c.socket=NULL;tftpClientCloseFile(&c);CHECK(c.state!=TFTP_CLIENT_STATE_CLOSED);}
  else abort();
  return 71;
 }
 memset(&c,0x43,sizeof c);memcpy(&expect,&c,sizeof c);tftpClientDeinit(NULL);CHECK(!memcmp(&c,&expect,sizeof c));CHECK(tftpClientCloseFile(NULL)==ERROR_INVALID_PARAMETER);
 for(unsigned k=0;k<256;k++) {
  memset(&c,k,sizeof c);c.socket=NULL;memset(&expect,0,sizeof expect);tftpClientDeinit(&c);CHECK(!memcmp(&c,&expect,sizeof c));CHECK(c.socket==NULL);
  memset(&c,k,sizeof c);c.socket=NULL;memcpy(&expect,&c,sizeof c);expect.state=TFTP_CLIENT_STATE_CLOSED;CHECK(tftpClientCloseFile(&c)==NO_ERROR);CHECK(!memcmp(&c,&expect,sizeof c));CHECK(c.state==TFTP_CLIENT_STATE_CLOSED);
 }
 for(unsigned kind=0;kind<5;kind++)for(unsigned target=0;target<2;target++) {
  memset(&c,0x93,sizeof c);memset(&s,0,sizeof s);s.netContext=&n;s.type=kind==0?SOCKET_TYPE_UNUSED:kind==1?SOCKET_TYPE_DGRAM:kind==2?SOCKET_TYPE_RAW_IP:kind==3?SOCKET_TYPE_RAW_ETH:99;c.socket=&s;memcpy(&se,&s,sizeof s);memcpy(&ne,&n,sizeof n);if(kind>=1&&kind<=3)se.type=SOCKET_TYPE_UNUSED;
  if(target==0){memset(&expect,0,sizeof expect);tftpClientDeinit(&c);}else{memcpy(&expect,&c,sizeof c);expect.socket=NULL;expect.state=TFTP_CLIENT_STATE_CLOSED;CHECK(tftpClientCloseFile(&c)==NO_ERROR);}
  CHECK(!memcmp(&c,&expect,sizeof c));CHECK(!memcmp(&s,&se,sizeof s));CHECK(!memcmp(&n,&ne,sizeof n));
 }
 long page=sysconf(_SC_PAGESIZE);CHECK(page>0 && sizeof c<(size_t)page);size_t off=offsetof(TftpClientContext,state);CHECK(off>offsetof(TftpClientContext,socket));
 unsigned char *mem=mmap(NULL,(size_t)page*2,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(mem!=MAP_FAILED);TftpClientContext *sparse=(TftpClientContext *)(mem+page-off);CHECK((uintptr_t)sparse%_Alignof(TftpClientContext)==0);memset(sparse,0x7b,sizeof *sparse);sparse->socket=NULL;memcpy(&expect,sparse,sizeof expect);expect.state=TFTP_CLIENT_STATE_CLOSED;CHECK(mprotect(mem,(size_t)page,PROT_READ)==0);CHECK(tftpClientCloseFile(sparse)==NO_ERROR);CHECK(!memcmp(sparse,&expect,sizeof expect));CHECK(munmap(mem,(size_t)page*2)==0);
 printf("checks=%u\n",checks);return 0;
}
