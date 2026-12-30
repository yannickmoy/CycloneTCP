#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "core/net.h"
#include "dhcpv6/dhcpv6_client_misc.h"
static const uint8_t *base;static unsigned calls;static size_t offsets[16];
void proofObserveNa(const Dhcpv6Option*p){(void)p;}
void proofObserveAddr(const Dhcpv6Option*p){if(calls<16)offsets[calls]=(const uint8_t*)p-base;calls++;}
static void half(uint8_t*p,unsigned n){p[0]=(uint8_t)(n>>8);p[1]=(uint8_t)n;}
static void word(uint8_t*p,uint32_t n){p[0]=(uint8_t)(n>>24);p[1]=(uint8_t)(n>>16);p[2]=(uint8_t)(n>>8);p[3]=(uint8_t)n;}
static void addr(uint8_t*p,uint8_t first,uint32_t life){half(p,5);half(p+2,24);p[4]=first;word(p+20,life-1);word(p+24,life);}
int main(int argc,char**argv){uint8_t *raw=calloc(1,144);if(!raw){fputs("WITNESS_ALLOCATION_FAILED\n",stderr);return 77;}Dhcpv6ClientContext c={0};NetInterface f={0};c.interface=&f;f.id=7;half(raw,3);half(raw+2,140);word(raw+4,7);word(raw+8,1);word(raw+12,2);half(raw+16,65000);half(raw+18,96);addr(raw+44,0x30,7);addr(raw+116,0x20,5);base=raw;error_t e=dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)raw);unsigned n=(c.ia.addrList[0].validLifetime!=0)+(c.ia.addrList[1].validLifetime!=0);printf("WITNESS result=%d active=%u first=%u/%u second=%u/%u calls=%u offsets=",e,n,c.ia.addrList[0].addr.b[0],c.ia.addrList[0].validLifetime,c.ia.addrList[1].addr.b[0],c.ia.addrList[1].validLifetime,calls);for(unsigned i=0;i<calls&&i<16;i++)printf("%zu,",offsets[i]);puts("");fflush(stdout);unsigned expected=argc>1?(unsigned)strtoul(argv[1],NULL,10):2;if(e!=NO_ERROR||n!=expected||c.ia.addrList[0].validLifetime!=5||c.ia.addrList[0].addr.b[0]!=0x20)abort();if(expected==1&&(calls!=1||c.ia.addrList[1].validLifetime))abort();if(expected==2&&(c.ia.addrList[1].validLifetime!=7||c.ia.addrList[1].addr.b[0]!=0x30))abort();free(raw);return 0;}
