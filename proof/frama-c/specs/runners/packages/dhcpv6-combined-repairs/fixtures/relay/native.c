#define _GNU_SOURCE
#include <unistd.h>
#include <sys/mman.h>
#include "private-contracts.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(NET_RTOS_SUPPORT==DISABLED && DHCPV6_RELAY_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED,"captured no-RTOS relay profile");
_Static_assert(DHCPV6_RELAY_MAX_CLIENT_INTERFACES==8 && SOCKET_MAX_COUNT==16 && SOCKET_MAX_MULTICAST_GROUPS==1,"captured capacities");
static unsigned checks,cases,stop_calls,null_cases;
#define CHECK(x) do { checks++;assert(x); } while(0)
static void frame(const void*a,const void*b,size_t n,const unsigned char*mask){for(size_t i=0;i<n;i++)if(!mask[i])CHECK(((const unsigned char*)a)[i]==((const unsigned char*)b)[i]);}
static void stop_frame(Dhcpv6RelayContext*c,NetContext*n,NetInterface*ifs,Dhcpv6RelaySettings*s,unsigned count,int repaired){
 Dhcpv6RelayContext oldc;NetContext oldn;NetInterface oldifs[9];Dhcpv6RelaySettings olds;memcpy(&oldc,c,sizeof oldc);memcpy(&oldn,n,sizeof oldn);memcpy(oldifs,ifs,sizeof oldifs);memcpy(&olds,s,sizeof olds);systime_t ticks=systemTicks;
 CHECK(dhcpv6RelayStop(c)==NO_ERROR);stop_calls++;CHECK(c->serverSocket==NULL);for(unsigned i=0;i<count;i++)CHECK(c->clientSockets[i]==NULL);for(unsigned i=0;i<=count;i++)CHECK(n->socketTable[i].type==SOCKET_TYPE_UNUSED);
 fprintf(stderr,"STATE after-stop count=%u running=%d expected_repaired=%d\n",count,(int)c->running,repaired);CHECK(c->running==(repaired?FALSE:TRUE));
 unsigned char cm[sizeof *c],nm[sizeof *n];memset(cm,0,sizeof cm);memset(nm,0,sizeof nm);memset(cm+offsetof(Dhcpv6RelayContext,serverSocket),1,sizeof c->serverSocket);memset(cm+offsetof(Dhcpv6RelayContext,clientSockets),1,count*sizeof(c->clientSockets[0]));memset(cm+offsetof(Dhcpv6RelayContext,running),1,sizeof c->running);
 for(unsigned i=0;i<=count;i++){memset(nm+((unsigned char*)&n->socketTable[i].type-(unsigned char*)n),1,sizeof n->socketTable[i].type);memset(nm+((unsigned char*)&n->socketTable[i].multicastGroups[0].addr-(unsigned char*)n),1,sizeof n->socketTable[i].multicastGroups[0].addr);}
 frame(c,&oldc,sizeof *c,cm);frame(n,&oldn,sizeof *n,nm);CHECK(memcmp(ifs,oldifs,sizeof oldifs)==0);CHECK(memcmp(s,&olds,sizeof olds)==0);CHECK(systemTicks==ticks);
}
static void lifecycle(unsigned count,int repaired){
 NetContext n={0};NetInterface ifs[9]={0};Dhcpv6RelayContext c;Dhcpv6RelaySettings s;memset(&s,0x6a,sizeof s);for(unsigned i=0;i<9;i++)ifs[i].netContext=&n;systemTicks=0;
 CHECK(socketInit(&n)==NO_ERROR);dhcpv6RelayGetDefaultSettings(&s);CHECK(s.numClientInterfaces==0);s.serverInterface=&ifs[0];s.numClientInterfaces=count;for(unsigned i=0;i<count;i++)s.clientInterfaces[i]=&ifs[i+1];CHECK(dhcpv6RelayInit(&c,&s)==NO_ERROR);CHECK(dhcpv6RelayStart(&c)==NO_ERROR);CHECK(c.running==TRUE);CHECK(c.serverSocket==&n.socketTable[0]);for(unsigned i=0;i<count;i++)CHECK(c.clientSockets[i]==&n.socketTable[i+1]);
 stop_frame(&c,&n,ifs,&s,count,repaired);Dhcpv6RelayContext oldc;NetContext oldn;memcpy(&oldc,&c,sizeof c);memcpy(&oldn,&n,sizeof n);error_t e=dhcpv6RelayStart(&c);fprintf(stderr,"STATE restart count=%u error=%d\n",count,(int)e);CHECK(e==(repaired?NO_ERROR:ERROR_ALREADY_RUNNING));
 if(repaired){CHECK(c.running==TRUE);stop_frame(&c,&n,ifs,&s,count,1);memcpy(&oldc,&c,sizeof c);memcpy(&oldn,&n,sizeof n);CHECK(dhcpv6RelayStop(&c)==NO_ERROR);}
 CHECK(memcmp(&c,&oldc,sizeof c)==0);CHECK(memcmp(&n,&oldn,sizeof n)==0);cases++;
}
static void quiet(void){
 CHECK(dhcpv6RelayStop(NULL)==ERROR_INVALID_PARAMETER);Dhcpv6RelayContext c,old;memset(&c,0xa5,sizeof c);c.running=FALSE;memcpy(&old,&c,sizeof c);CHECK(dhcpv6RelayStop(&c)==NO_ERROR);CHECK(memcmp(&c,&old,sizeof c)==0);
 long page=sysconf(_SC_PAGESIZE);CHECK(page>0);size_t n=(sizeof c+(size_t)page-1)/(size_t)page*(size_t)page;void*p=mmap(NULL,n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(p!=MAP_FAILED);memcpy(p,&c,sizeof c);CHECK(mprotect(p,n,PROT_READ)==0);CHECK(dhcpv6RelayStop(p)==NO_ERROR);CHECK(memcmp(p,&old,sizeof c)==0);CHECK(munmap(p,n)==0);
}
static void null_sockets(int repaired){
 for(unsigned count=0;count<=8;count++){Dhcpv6RelayContext c,old;memset(&c,0x7b,sizeof c);c.running=TRUE;c.serverSocket=NULL;c.numClientInterfaces=count;for(unsigned i=0;i<count;i++)c.clientSockets[i]=NULL;memcpy(&old,&c,sizeof c);CHECK(dhcpv6RelayStop(&c)==NO_ERROR);CHECK(c.running==(repaired?FALSE:TRUE));unsigned char mask[sizeof c];memset(mask,0,sizeof mask);memset(mask+offsetof(Dhcpv6RelayContext,running),1,sizeof c.running);frame(&c,&old,sizeof c,mask);null_cases++;}
}
int main(int argc,char**argv){int repaired=argc==1||strcmp(argv[1],"observe");quiet();lifecycle(1,repaired);lifecycle(3,repaired);lifecycle(8,repaired);null_sockets(repaired);CHECK(cases==3&&null_cases==9);printf("mode=%s cases=%u stop_calls=%u null_cases=%u checks=%u\n",repaired?"desired":"observe",cases,stop_calls,null_cases,checks);return 0;}
