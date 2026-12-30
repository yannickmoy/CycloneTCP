#define _GNU_SOURCE
#include <sys/mman.h>
#include <unistd.h>
#include <assert.h>
#include <limits.h>
#include "core/net.h"
#include "dhcp/dhcp_common.h"
#include "dhcpv6/dhcpv6_common.h"
#include "dhcpv6/dhcpv6_debug.h"
#include "debug.h"
uint32_t testT2(uint32_t lease);
size_t testDebugCounter(void);
size_t testMessageCounter(void);
static unsigned checks;
#define CHECK(x) do { checks++; assert(x); } while(0)
static void normal(void) {
 uint8_t v4[DHCP_MAX_MSG_SIZE],v6[DHCPV6_MAX_MSG_SIZE],payload[255],copy[DHCP_MAX_MSG_SIZE];size_t n;Dhcpv6Option *o,*s;
 memset(payload,0x39,sizeof(payload));memset(v4,0xa5,sizeof(v4));n=sizeof(DhcpMessage)+1;v4[n-1]=DHCP_OPT_END;
 CHECK(dhcpAddOption((DhcpMessage*)v4,&n,77,payload,3)==NO_ERROR);CHECK(n==sizeof(DhcpMessage)+6);CHECK(v4[n-1]==DHCP_OPT_END);CHECK(dhcpGetOption((DhcpMessage*)v4,n,77)->length==3);
 memcpy(copy,v4,sizeof(v4));n=DHCP_MAX_MSG_SIZE-2;CHECK(dhcpAddOption((DhcpMessage*)v4,&n,77,NULL,0)==NO_ERROR);CHECK(n==DHCP_MAX_MSG_SIZE);
 memcpy(v4,copy,sizeof(v4));n=DHCP_MAX_MSG_SIZE;CHECK(dhcpAddOption((DhcpMessage*)v4,&n,77,NULL,0)==ERROR_BUFFER_OVERFLOW);CHECK(n==DHCP_MAX_MSG_SIZE);CHECK(memcmp(v4,copy,sizeof(v4))==0);
 n=0;CHECK(dhcpAddOption(NULL,&n,0,NULL,SIZE_MAX)==ERROR_INVALID_PARAMETER);CHECK(dhcpAddOption((DhcpMessage*)v4,&n,0,NULL,SIZE_MAX)==ERROR_INVALID_LENGTH);n=SIZE_MAX;CHECK(dhcpAddOption((DhcpMessage*)v4,&n,0,NULL,1)==ERROR_INVALID_PARAMETER);CHECK(dhcpAddOption((DhcpMessage*)v4,&n,0,payload,256)==ERROR_INVALID_LENGTH);
 memset(v6,0xa5,sizeof(v6));n=sizeof(Dhcpv6Message);o=dhcpv6AddOption(v6,&n,5,payload,3);CHECK(o==(Dhcpv6Option*)(v6+sizeof(Dhcpv6Message)));CHECK(n==sizeof(Dhcpv6Message)+7);CHECK(ntohs(o->length)==3);CHECK(dhcpv6GetOption(v6+sizeof(Dhcpv6Message),7,5)==o);CHECK(dhcpv6GetOption(v6+sizeof(Dhcpv6Message),6,5)==NULL);CHECK(dhcpv6GetOption(NULL,0,5)==NULL);
 n=sizeof(Dhcpv6Message);o=dhcpv6AddOption(v6,&n,3,NULL,0);CHECK(o!=NULL);s=dhcpv6AddSubOption(o,&n,8,payload,2);CHECK(s!=NULL);CHECK(ntohs(o->length)==6);CHECK(ntohs(s->length)==2);CHECK(n==sizeof(Dhcpv6Message)+10);
 n=DHCPV6_MAX_MSG_SIZE-sizeof(Dhcpv6Option);CHECK(dhcpv6AddOption(v6,&n,5,NULL,0)!=NULL);CHECK(n==DHCPV6_MAX_MSG_SIZE);CHECK(dhcpv6AddOption(v6,&n,5,NULL,0)==NULL);
 CHECK(dhcpv6AddOption(NULL,&n,1,NULL,SIZE_MAX)==NULL);CHECK(dhcpv6AddOption(v6,NULL,1,NULL,SIZE_MAX)==NULL);
 for(size_t len=0;len<16;len++){memset(v6,0,sizeof(v6));CHECK(dhcpv6GetOption(v6,len,1)==NULL);}
 FILE *save=stderr,*f=tmpfile();CHECK(f!=NULL);stderr=f;debugDisplayArray(f,"p",NULL,0);debugDisplayArray(f,"p",payload,17);fflush(f);rewind(f);char text[100]={0};size_t count=fread(text,1,sizeof(text)-1,f);CHECK(count==57);CHECK(strcmp(text,"p39 39 39 39 39 39 39 39 39 39 39 39 39 39 39 39 \r\np39 \r\n")==0);stderr=save;fclose(f);
}
int main(int argc,char **argv){assert(argc==2);uint8_t *b;size_t n;
 if(!strcmp(argv[1],"normal"))normal();
 else if(!strcmp(argv[1],"wrap4")){b=calloc(1,DHCP_MAX_MSG_SIZE);n=SIZE_MAX;CHECK(dhcpAddOption((DhcpMessage*)b,&n,1,NULL,0)==ERROR_BUFFER_OVERFLOW);CHECK(n==SIZE_MAX);free(b);}
 else if(!strcmp(argv[1],"wrap6")){b=calloc(1,DHCPV6_MAX_MSG_SIZE);n=SIZE_MAX;CHECK(dhcpv6AddOption(b,&n,1,NULL,0)==NULL);CHECK(n==SIZE_MAX);free(b);}
 else if(!strcmp(argv[1],"wrapsub")){b=calloc(1,DHCPV6_MAX_MSG_SIZE);n=SIZE_MAX;CHECK(dhcpv6AddSubOption((Dhcpv6Option*)b,&n,1,NULL,0)==NULL);CHECK(n==SIZE_MAX);free(b);}
 else if(!strcmp(argv[1],"null-count")){Dhcpv6Option o={0};CHECK(dhcpv6AddSubOption(&o,NULL,1,NULL,0)==NULL);}
 else if(!strcmp(argv[1],"base-limit")){b=calloc(1,UINT16_MAX+16u);Dhcpv6Option *o=(Dhcpv6Option*)b;o->length=htons(UINT16_MAX);n=sizeof(Dhcpv6Message)+sizeof(Dhcpv6Option);CHECK(dhcpv6AddSubOption(o,&n,1,NULL,0)==NULL);CHECK(ntohs(o->length)==UINT16_MAX);CHECK(n==sizeof(Dhcpv6Message)+sizeof(Dhcpv6Option));free(b);}
 else if(!strcmp(argv[1],"oro")){uint8_t bytes[]={0,6,0,6,0,1,0,23,255,255};FILE *save=stderr,*f=tmpfile();CHECK(f!=NULL);stderr=f;CHECK(dhcpv6DumpOroOption((Dhcpv6Option*)bytes,0)==NO_ERROR);fflush(f);rewind(f);char t[300]={0};fread(t,1,sizeof(t)-1,f);stderr=save;fclose(f);CHECK(strstr(t,"1 (Client Identifier option)")!=NULL);CHECK(strstr(t,"23 (DNS Recursive Name Server option)")!=NULL);CHECK(strstr(t,"65535 (Unknown option)")!=NULL);}
 else if(!strcmp(argv[1],"t2")){uint32_t edge[]={0,1,7,8,9,UINT32_MAX/7,UINT32_MAX/7+1,UINT32_MAX-1};for(size_t i=0;i<arraysize(edge);i++)CHECK(testT2(edge[i])==(uint64_t)edge[i]*7/8);uint32_t x=1;for(unsigned i=0;i<1000000;i++){x=x*1664525u+1013904223u;if(x!=UINT32_MAX)CHECK(testT2(x)==(uint64_t)x*7/8);}}
 else if(!strcmp(argv[1],"counter-width")){CHECK(testDebugCounter()==(size_t)UINT_MAX+1);CHECK(testMessageCounter()==(size_t)UINT_MAX+1);}
 else if(!strcmp(argv[1],"large-get")){if(SIZE_MAX<=UINT_MAX)return 77;size_t edge=(size_t)UINT_MAX+1,total=edge+4;b=mmap(NULL,total,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS|MAP_NORESERVE,-1,0);CHECK(b!=MAP_FAILED);for(size_t i=0;i<edge;i+=65536){b[i]=0;b[i+1]=1;b[i+2]=255;b[i+3]=252;}b[edge]=0;b[edge+1]=42;b[edge+2]=0;b[edge+3]=0;CHECK(dhcpv6GetOption(b,total,42)==(Dhcpv6Option*)(b+edge));CHECK(munmap(b,total)==0);}
 else return 2;printf("PASS %s checks=%u\n",argv[1],checks);return 0;}
