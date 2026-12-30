#define _GNU_SOURCE
#include <unistd.h>
#include <sys/mman.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
/* Include the unchanged source-derived net unit to expose its real static pointer only to this fixture. */
#include "core/net-unit.c"
static unsigned checks;
#define CHECK(x) do { checks++; if(!(x)) { fprintf(stderr,"check %u line %d\n",checks,__LINE__); abort(); } }while(0)
int main(int argc,char **argv) {
 TftpClientContext c,expect; NetContext n={0}; Socket s;
 if(argc>1) {
  if(!strcmp(argv[1],"init-invalid")) tftpClientInit((TftpClientContext *)1);
  else if(!strcmp(argv[1],"close-null")) tftpClientCloseConnection(NULL);
  else if(!strcmp(argv[1],"close-socket")) { c.socket=(Socket *)1; tftpClientCloseConnection(&c); }
  else if(!strcmp(argv[1],"close-network")) { memset(&s,0,sizeof s);s.type=SOCKET_TYPE_UNUSED;c.socket=&s;tftpClientCloseConnection(&c); }
  else abort();
  return 71;
 }
 CHECK(tftpClientInit(NULL)==ERROR_INVALID_PARAMETER);
 for(unsigned k=0;k<256;k++) {
  memset(&c,k,sizeof c);memset(&expect,0,sizeof expect);
  netDefaultContext=(k%3==0)?NULL:(k%3==1?&n:(NetContext *)1);
  expect.netContext=netDefaultContext;expect.state=TFTP_CLIENT_STATE_CLOSED;
  CHECK(tftpClientInit(&c)==NO_ERROR);CHECK(!memcmp(&c,&expect,sizeof c));CHECK(c.netContext==netGetDefaultContext());
 }
 for(unsigned kind=0;kind<5;kind++) {
  memset(&c,0x93,sizeof c);memset(&s,0,sizeof s);s.netContext=&n;
  s.type=kind==0?SOCKET_TYPE_UNUSED:kind==1?SOCKET_TYPE_DGRAM:kind==2?SOCKET_TYPE_RAW_IP:kind==3?SOCKET_TYPE_RAW_ETH:99;
  c.socket=&s;expect=c;expect.socket=NULL;
  tftpClientCloseConnection(&c);CHECK(!memcmp(&c,&expect,sizeof c));CHECK(s.type==(kind>=1&&kind<=3?SOCKET_TYPE_UNUSED:kind==0?SOCKET_TYPE_UNUSED:99));
 }
 memset(&c,0x34,sizeof c);c.socket=NULL;expect=c;tftpClientCloseConnection(&c);CHECK(!memcmp(&c,&expect,sizeof c));
 long page=sysconf(_SC_PAGESIZE);CHECK(page>0 && sizeof c<=(size_t)page);
 TftpClientContext *ro=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(ro!=MAP_FAILED);memset(ro,0,sizeof *ro);CHECK(mprotect(ro,(size_t)page,PROT_READ)==0);tftpClientCloseConnection(ro);CHECK(ro->socket==NULL);CHECK(munmap(ro,(size_t)page)==0);
 memset(&c,0x43,sizeof c);c.socket=NULL;tftpClientDeinit(&c);memset(&expect,0,sizeof expect);CHECK(!memcmp(&c,&expect,sizeof c));
 memset(&c,0x43,sizeof c);c.socket=NULL;expect=c;expect.state=TFTP_CLIENT_STATE_CLOSED;CHECK(tftpClientCloseFile(&c)==NO_ERROR);CHECK(!memcmp(&c,&expect,sizeof c));
 CHECK(tftpClientCloseFile(NULL)==ERROR_INVALID_PARAMETER);tftpClientDeinit(NULL);
 printf("checks=%u\n",checks);return 0;
}
