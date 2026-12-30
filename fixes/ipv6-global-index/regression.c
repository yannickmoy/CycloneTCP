#include <assert.h>
#include <limits.h>
#include "core/net.h"
#include "ipv6/ipv6_misc.h"
#include "ipv6/ipv6_multicast.h"
/* Excluded Ethernet backend; never a successful substitute. */
error_t ipv6JoinMulticastGroup(NetInterface *i,const Ipv6Addr *a){(void)i;(void)a;abort();}
error_t ipv6LeaveMulticastGroup(NetInterface *i,const Ipv6Addr *a){(void)i;(void)a;abort();}
static unsigned count;
#define CHECK(x) do{count++;assert(x);}while(0)
int main(int argc,char **argv){assert(argc==2);NetContext *net=calloc(1,sizeof(NetContext));NetInterface *it=calloc(1,sizeof(NetInterface));CHECK(net&&it);it->netContext=net;Ipv6Addr a=IPV6_ADDR(0x2001,0xdb8,0,0,0,0,0,7),out;for(uint_t k=0;k<IPV6_ADDR_LIST_SIZE;k++){it->ipv6Context.addrList[k].addr=a;it->ipv6Context.addrList[k].addr.b[15]=(uint8_t)(k+10);it->ipv6Context.addrList[k].state=IPV6_ADDR_STATE_PREFERRED;}
 if(!strcmp(argv[1],"normal")){for(uint_t k=0;k<IPV6_ADDR_LIST_SIZE-1;k++){CHECK(ipv6GetGlobalAddrState(it,k)==IPV6_ADDR_STATE_PREFERRED);CHECK(ipv6GetGlobalAddr(it,k,&out)==NO_ERROR);CHECK(out.b[15]==k+11);it->ndpContext.dupAddrDetectTransmits=0;CHECK(ipv6SetGlobalAddr(it,k,&a)==NO_ERROR);CHECK(it->ipv6Context.addrList[k+1].state==IPV6_ADDR_STATE_PREFERRED);CHECK(memcmp(&it->ipv6Context.addrList[k+1].addr,&a,sizeof(a))==0);it->ndpContext.dupAddrDetectTransmits=1;CHECK(ipv6SetGlobalAddr(it,k,&a)==NO_ERROR);CHECK(it->ipv6Context.addrList[k+1].state==IPV6_ADDR_STATE_TENTATIVE);CHECK(ipv6GetGlobalAddr(it,k,&out)==NO_ERROR);CHECK(memcmp(&out,&IPV6_UNSPECIFIED_ADDR,sizeof(out))==0);}CHECK(it->ipv6Context.addrList[0].addr.b[15]==10);uint_t bad[]={IPV6_ADDR_LIST_SIZE-1,IPV6_ADDR_LIST_SIZE,UINT_MAX-1};for(unsigned k=0;k<arraysize(bad);k++){CHECK(ipv6GetGlobalAddrState(it,bad[k])==IPV6_ADDR_STATE_INVALID);CHECK(ipv6GetGlobalAddr(it,bad[k],&out)==ERROR_OUT_OF_RANGE);CHECK(memcmp(&out,&IPV6_UNSPECIFIED_ADDR,sizeof(out))==0);CHECK(ipv6SetGlobalAddr(it,bad[k],&a)==ERROR_OUT_OF_RANGE);}CHECK(ipv6SetGlobalAddr(NULL,UINT_MAX,&a)==ERROR_INVALID_PARAMETER);CHECK(ipv6SetGlobalAddr(it,UINT_MAX,NULL)==ERROR_INVALID_PARAMETER);CHECK(ipv6GetGlobalAddr(NULL,UINT_MAX,&out)==ERROR_INVALID_PARAMETER);CHECK(ipv6GetGlobalAddr(it,UINT_MAX,NULL)==ERROR_INVALID_PARAMETER);CHECK(ipv6GetGlobalAddrState(NULL,UINT_MAX)==IPV6_ADDR_STATE_INVALID);}
 else if(!strcmp(argv[1],"state-wrap"))CHECK(ipv6GetGlobalAddrState(it,UINT_MAX)==IPV6_ADDR_STATE_INVALID);
 else if(!strcmp(argv[1],"get-wrap")){CHECK(ipv6GetGlobalAddr(it,UINT_MAX,&out)==ERROR_OUT_OF_RANGE);CHECK(memcmp(&out,&IPV6_UNSPECIFIED_ADDR,sizeof(out))==0);}
 else if(!strcmp(argv[1],"set-wrap")){CHECK(ipv6SetGlobalAddr(it,UINT_MAX,&a)==ERROR_OUT_OF_RANGE);CHECK(it->ipv6Context.addrList[0].addr.b[15]==10);}
 else if(!strcmp(argv[1],"unused-invalid")){CHECK(ipv6SetGlobalAddr((NetInterface*)1,UINT_MAX,(Ipv6Addr*)1)==ERROR_OUT_OF_RANGE);CHECK(ipv6GetGlobalAddr((NetInterface*)1,UINT_MAX,&out)==ERROR_OUT_OF_RANGE);CHECK(memcmp(&out,&IPV6_UNSPECIFIED_ADDR,sizeof(out))==0);CHECK(ipv6GetGlobalAddrState((NetInterface*)1,UINT_MAX)==IPV6_ADDR_STATE_INVALID);}
 else return 2;free(it);free(net);printf("PASS %s checks=%u\n",argv[1],count);return 0;}
