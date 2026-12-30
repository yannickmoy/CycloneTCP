#include <unistd.h>
#include "private-contracts.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
static unsigned checks;
#define CHECK(x) do { checks++;if(!(x)){fprintf(stderr,"CHECK %u line %d\n",checks,__LINE__);abort();}}while(0)
static void direct(unsigned seed,unsigned count,unsigned stop,unsigned cycle)
{
 Dhcpv6ClientContext c,before;NetInterface nodes[4],original[4];NetContext n,nb;
 memset(&c,0xa7,sizeof(c));memset(nodes,0,sizeof(nodes));memset(&n,0,sizeof(n));
 c.interface=&nodes[0]; n.numInterfaces=count;
 for(unsigned k=0;k<4;k++){
  nodes[k].netContext=&n;
#if ETH_SUPPORT == ENABLED
  nodes[k].parent=(k==3)?(cycle?&nodes[0]:NULL):&nodes[k+1];
  if(k==stop)for(unsigned j=0;j<6;j++)nodes[k].macAddr.b[j]=(uint8_t)(seed+j+1);
#else
  for(unsigned j=0;j<8;j++)nodes[k].eui64.b[j]=(uint8_t)(seed+j);
#endif
 }
 before=c;memcpy(original,nodes,sizeof(nodes));nb=n;
 unsigned idx=0;
#if ETH_SUPPORT == ENABLED
 for(unsigned k=0;k<count;k++){
  int nonzero=0;for(unsigned j=0;j<6;j++)nonzero|=original[idx].macAddr.b[j];
  if(nonzero||(!cycle&&idx==3))break;
  idx=(idx+1)%4;
 }
 const uint8_t *addr=original[idx].macAddr.b;unsigned len=6,hw=1;
#else
 const uint8_t *addr=original[0].eui64.b;unsigned len=8,hw=27;
#endif
 CHECK(dhcpv6ClientGenerateDuid(&c)==NO_ERROR);
 CHECK(c.clientIdLen==len+4);CHECK(c.clientId[0]==0&&c.clientId[1]==3&&c.clientId[2]==0&&c.clientId[3]==hw);
 CHECK(memcmp(c.clientId+4,addr,len)==0);
 memcpy(before.clientId,c.clientId,len+4);before.clientIdLen=c.clientIdLen;
 CHECK(memcmp(&before,&c,sizeof(c))==0);CHECK(memcmp(original,nodes,sizeof(nodes))==0);CHECK(memcmp(&nb,&n,sizeof(n))==0);
}
int main(int argc,char **argv)
{
 if(argc>1){
  if(!strcmp(argv[1],"null"))dhcpv6ClientGenerateDuid(NULL);
  else if(!strcmp(argv[1],"interface")){Dhcpv6ClientContext c; c.interface=NULL;dhcpv6ClientGenerateDuid(&c);}
  else if(!strcmp(argv[1],"false")){direct(0,0,0,0);CHECK(0);}
  else abort();
  abort();
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned count=0;count<6;count++)for(unsigned stop=0;stop<5;stop++)for(unsigned cycle=0;cycle<2;cycle++)direct(seed,count,stop,cycle);
 Dhcpv6ClientContext c;NetInterface i={0};NetContext n={0};Dhcpv6ClientSettings s={0};i.netContext=&n;s.interface=&i;
 CHECK(dhcpv6ClientInit(NULL,NULL)==ERROR_INVALID_PARAMETER);CHECK(dhcpv6ClientInit(&c,NULL)==ERROR_INVALID_PARAMETER);Dhcpv6ClientSettings bad={0};CHECK(dhcpv6ClientInit(&c,&bad)==ERROR_INVALID_PARAMETER);
 CHECK(dhcpv6ClientInit(&c,&s)==NO_ERROR);CHECK(i.dhcpv6ClientContext==&c);CHECK(c.clientIdLen==sizeof(Dhcpv6DuidLl));CHECK(c.running==FALSE&&c.state==DHCPV6_STATE_INIT);
 printf("PASS checks=%u profile=%s duid=%zu\n",checks,
#if ETH_SUPPORT == ENABLED
 "ethernet",
#else
 "nonethernet",
#endif
 sizeof(Dhcpv6DuidLl));return 0;
}
