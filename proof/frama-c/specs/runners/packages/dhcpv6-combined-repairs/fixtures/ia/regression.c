#define _GNU_SOURCE
#include <unistd.h>
#include <sys/mman.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#include "core/net.h"
#include "dhcpv6/dhcpv6_client_misc.h"
static unsigned long checks,na_entries,addr_entries;
static const uint8_t *base;
static size_t offsets[256],noff;
void proofObserveNa(const Dhcpv6Option *p){(void)p;na_entries++;}
void proofObserveAddr(const Dhcpv6Option *p){addr_entries++;if(base && noff<256)offsets[noff++]=(const uint8_t *)p-base;}
#define CHECK(x) do{checks++;if(!(x)){fprintf(stderr,"oracle line %d: %s\n",__LINE__,#x);abort();}}while(0)
static void word(uint8_t*p,uint32_t x){p[0]=(uint8_t)(x>>24);p[1]=(uint8_t)(x>>16);p[2]=(uint8_t)(x>>8);p[3]=(uint8_t)x;}
static void half(uint8_t*p,uint16_t x){p[0]=(uint8_t)(x>>8);p[1]=(uint8_t)x;}
static void na(uint8_t*p,uint16_t len,uint32_t id,uint32_t t1,uint32_t t2){half(p,3);half(p+2,len);word(p+4,id);word(p+8,t1);word(p+12,t2);}
static void addr(uint8_t*p,uint16_t len,uint32_t v,uint32_t pref){half(p,5);half(p+2,len);memset(p+4,0,16);p[4]=0x20;word(p+20,pref);word(p+24,v);}
static void status(uint8_t*p,unsigned s){half(p,13);half(p+2,2);half(p+4,(uint16_t)s);}
static void negative(const char *n){
 Dhcpv6ClientContext c={0};NetInterface f={0};uint8_t p[64]={0};c.interface=&f;na(p,12,0,0,0);
 if(!strcmp(n,"null-na-context")){half(p+2,0);(void)dhcpv6ClientParseIaNaOption(NULL,(Dhcpv6Option*)p);}
 else if(!strcmp(n,"null-addr-option"))(void)dhcpv6ClientParseIaAddrOption(NULL,NULL);
 else if(!strcmp(n,"null-na-interface")){c.interface=NULL;(void)dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)p);}
 else if(!strcmp(n,"short-length-field")){uint8_t*q=malloc(3);CHECK(q);q[2]=0;(void)dhcpv6ClientParseIaAddrOption(NULL,(Dhcpv6Option*)q);}
 else if(!strcmp(n,"short-lifetime")){uint8_t*q=calloc(1,27);CHECK(q);half(q+2,24);(void)dhcpv6ClientParseIaAddrOption(NULL,(Dhcpv6Option*)q);}
 else if(!strcmp(n,"admitted-null-context")){addr(p,24,0,0);(void)dhcpv6ClientParseIaAddrOption(NULL,(Dhcpv6Option*)p);}
 else if(!strcmp(n,"admitted-na-tail")){uint8_t*q=calloc(1,16);CHECK(q);na(q,40,0,0,0);(void)dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)q);}
 else if(!strcmp(n,"readonly-na-write")){size_t z=(size_t)sysconf(_SC_PAGESIZE);Dhcpv6ClientContext*q=mmap(NULL,z+sizeof(*q),PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(q!=MAP_FAILED);q->interface=&f;CHECK(!mprotect(q,z+sizeof(*q),PROT_READ));(void)dhcpv6ClientParseIaNaOption(q,(Dhcpv6Option*)p);}
 else if(!strcmp(n,"wrong-zero-t2")){na(p,12,0,1,0);CHECK(dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)p)==ERROR_INVALID_PARAMETER);}
 else if(!strcmp(n,"wrong-zero-valid")){addr(p,24,0,0);CHECK(dhcpv6ClientParseIaAddrOption(&c,(Dhcpv6Option*)p)==ERROR_FAILURE);}
 else abort();fprintf(stderr,"NEGATIVE_RETURNED %s\n",n);exit(90);
}
int main(int argc,char**argv){if(argc>1){negative(argv[1]);return 99;}uint8_t p[512];Dhcpv6ClientContext c,before;NetInterface f,fb;
 for(unsigned l=0;l<24;l++){memset(p,0xa5,sizeof p);half(p+2,(uint16_t)l);CHECK(dhcpv6ClientParseIaAddrOption(NULL,(Dhcpv6Option*)p)==ERROR_INVALID_LENGTH);if(l<12){memset(&c,0xa5,sizeof c);c.interface=NULL;before=c;CHECK(dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)p)==ERROR_INVALID_LENGTH);CHECK(!memcmp(&c,&before,sizeof c));}}
 for(unsigned l=12;l<=65535;l++){memset(&c,0xa5,sizeof c);memset(&f,0xa5,sizeof f);c.interface=&f;f.id=8;na(p,(uint16_t)l,7,0,0);before=c;fb=f;CHECK(dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)p)==ERROR_WRONG_IDENTIFIER);CHECK(!memcmp(&c,&before,sizeof c));CHECK(!memcmp(&f,&fb,sizeof f));}
 const uint32_t vals[]={0,1,2,255,256,65535,65536,0x7fffffffU,0x80000000U,0xfffffffeU,UINT32_MAX};
 for(size_t a=0;a<sizeof vals/sizeof *vals;a++)for(size_t b=0;b<sizeof vals/sizeof *vals;b++){
  memset(&c,0,sizeof c);memset(&f,0,sizeof f);c.interface=&f;f.id=7;na(p,12,7,vals[a],vals[b]);before=c;error_t e=dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)p);if(vals[a]>vals[b]&&vals[b]>0){CHECK(e==ERROR_INVALID_PARAMETER);CHECK(!memcmp(&c,&before,sizeof c));}else{CHECK(e==ERROR_NO_ADDRESS);before.ia.t1=vals[a];before.ia.t2=vals[b];CHECK(!memcmp(&c,&before,sizeof c));}
  memset(&c,0,sizeof c);addr(p,24,vals[a],vals[b]);before=c;e=dhcpv6ClientParseIaAddrOption(vals[b]>vals[a]?NULL:&c,(Dhcpv6Option*)p);if(vals[b]>vals[a]){CHECK(e==ERROR_INVALID_PARAMETER);}else{CHECK(e==NO_ERROR);if(vals[a]){before.ia.addrList[0].addr.b[0]=0x20;before.ia.addrList[0].validLifetime=vals[a];before.ia.addrList[0].preferredLifetime=vals[b];}CHECK(!memcmp(&c,&before,sizeof c));}}
 for(unsigned s=0;s<8;s++){memset(&c,0,sizeof c);memset(&f,0,sizeof f);c.interface=&f;f.id=7;na(p,18,7,2,3);status(p+16,s);before=c;error_t e=dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)p);error_t expected=s==0?ERROR_NO_ADDRESS:s==2?ERROR_NO_ADDRESS:s==3?ERROR_NO_BINDING:s==4?ERROR_NOT_ON_LINK:ERROR_FAILURE;CHECK(e==expected);if(!s){before.ia.t1=2;before.ia.t2=3;}CHECK(!memcmp(&c,&before,sizeof c));addr(p,30,1,0);status(p+28,s);if(s)CHECK(dhcpv6ClientParseIaAddrOption(NULL,(Dhcpv6Option*)p)==ERROR_FAILURE);}
 for(unsigned slot=0;slot<3;slot++)for(unsigned same=0;same<3;same++)for(unsigned v=0;v<3;v++){
  memset(&c,0,sizeof c);memset(&f,0,sizeof f);c.interface=&f;for(unsigned i=0;i<2;i++){c.ia.addrList[i].validLifetime=i==slot?0:10;c.ia.addrList[i].preferredLifetime=9;c.ia.addrList[i].addr.b[0]=i==same?0x20:0x30+i;}before=c;fb=f;addr(p,24,v,v);CHECK(dhcpv6ClientParseIaAddrOption(&c,(Dhcpv6Option*)p)==NO_ERROR);if(v){int k=-1;for(int i=0;i<2;i++)if(before.ia.addrList[i].validLifetime&&before.ia.addrList[i].addr.b[0]==0x20){k=i;break;}if(k<0)for(int i=0;i<2;i++)if(!before.ia.addrList[i].validLifetime){k=i;break;}if(k>=0){memcpy(before.ia.addrList[k].addr.b,p+4,16);before.ia.addrList[k].validLifetime=v;before.ia.addrList[k].preferredLifetime=v;}}else for(int i=0;i<2;i++)if(before.ia.addrList[i].validLifetime&&before.ia.addrList[i].addr.b[0]==0x20)before.ia.addrList[i].validLifetime=0;CHECK(!memcmp(&c,&before,sizeof c));CHECK(!memcmp(&f,&fb,sizeof f));}
 const unsigned skips[]={0,4,28,32,100};
 for(unsigned k=0;k<5;k++){unsigned skip=skips[k];memset(&c,0,sizeof c);memset(&f,0,sizeof f);memset(p,0,sizeof p);c.interface=&f;f.id=7;na(p,(uint16_t)(12+skip+28),7,1,2);if(skip){half(p+16,65000);half(p+18,(uint16_t)(skip-4));}addr(p+16+skip,24,5,4);base=p;noff=0;CHECK(dhcpv6ClientParseIaNaOption(&c,(Dhcpv6Option*)p)==NO_ERROR);CHECK(c.ia.addrList[0].validLifetime==5);printf("CURSOR skip=%u calls=%zu offsets=",skip,noff);for(size_t i=0;i<noff;i++)printf("%zu,",offsets[i]);puts("");base=NULL;}
 {uint8_t msg[63]={2,1,2,3,0,1,0,1,1,0,2,0,1,2,0,7,0,1,1};memset(&c,0,sizeof c);memset(&f,0,sizeof f);c.interface=&f;f.id=7;c.state=DHCPV6_STATE_SOLICIT;c.transactionId=0x010203;c.clientIdLen=1;c.clientId[0]=1;c.retransmitCount=1;na(msg+19,40,7,2,3);addr(msg+35,24,5,4);dhcpv6ClientParseAdvertise(&c,(Dhcpv6Message*)msg,sizeof msg);CHECK(c.serverPreference==1);CHECK(c.ia.addrList[0].validLifetime==5);}
 {size_t z=(size_t)sysconf(_SC_PAGESIZE);uint8_t*q=mmap(NULL,z,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);CHECK(q!=MAP_FAILED);addr(q,24,1,2);CHECK(!mprotect(q,z,PROT_READ));CHECK(dhcpv6ClientParseIaAddrOption(NULL,(Dhcpv6Option*)q)==ERROR_INVALID_PARAMETER);CHECK(!munmap(q,z));}
 {Dhcpv6ClientContext sparse;Dhcpv6Option o;sparse.interface=NULL;o.length=0;CHECK(dhcpv6ClientParseIaNaOption(&sparse,&o)==ERROR_INVALID_LENGTH);CHECK(dhcpv6ClientParseIaAddrOption(NULL,&o)==ERROR_INVALID_LENGTH);}
 printf("IA_NATIVE na=%lu addr=%lu checks=%lu\n",na_entries,addr_entries,checks);return 0;}
