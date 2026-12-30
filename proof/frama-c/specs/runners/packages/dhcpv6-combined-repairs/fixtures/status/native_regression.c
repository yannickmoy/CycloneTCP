#include "core/net.h"
#include "dhcpv6/dhcpv6_debug.h"
#include "debug.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#if IPV6_SUPPORT != ENABLED || DHCPV6_TRACE_LEVEL != TRACE_LEVEL_DEBUG || NET_RTOS_SUPPORT != DISABLED
#error Required measured profile
#endif
static unsigned checks,cases;
#define CHECK(x) do { checks++; if(!(x)) { fprintf(stdout,"CHECK failed line %d: %s\n",__LINE__,#x); exit(40); } } while(0)
static const char *labels[]={"Success","Unspecified Failure","No Address Available","No Binding","Not On Link","Use Multicast"};
static void one(size_t n,unsigned code,unsigned level,unsigned mode)
{
 Dhcpv6Option *p=malloc(sizeof(*p)+n);CHECK(p!=NULL);memset(p,0,sizeof(*p)+n);p->length=htons((uint16_t)n);
 p->value[0]=(uint8_t)(code>>8);p->value[1]=(uint8_t)code;size_t m=n-2;
 for(size_t i=0;i<m;i++)p->value[2+i]=(uint8_t)(1+(i*37)%255);
 size_t visible=m;if(m&&mode){visible=mode==1?0:mode==2?m/2:m-1;p->value[2+visible]=0;}
 unsigned char *copy=malloc(sizeof(*p)+n);CHECK(copy!=NULL);memcpy(copy,p,sizeof(*p)+n);
 char *expected=malloc(n+256),*got=malloc(n+256);CHECK(expected&&got);const char *label=code<sizeof(labels)/sizeof(labels[0])?labels[code]:"Unknown";
 int head=snprintf(expected,n+256,"%*sStatus Code option (%u bytes)\r\n%*sCode = %u (%s)\r\n%*sMessage = ",(int)(level*2),"",(unsigned)n,(int)((level+1)*2),"",code,label,(int)((level+1)*2),"");CHECK(head>=0&&(size_t)head<256);
 memcpy(expected+head,p->value+2,visible);memcpy(expected+head+visible,"\r\n",2);size_t want=(size_t)head+visible+2;
 FILE *f=tmpfile();CHECK(f!=NULL);FILE *saved=stderr;stderr=f;error_t result=dhcpv6DumpStatusCodeOption(p,level);stderr=saved;
 CHECK(result==NO_ERROR);CHECK(fflush(f)==0);rewind(f);size_t used=fread(got,1,n+256,f);CHECK(!ferror(f));CHECK(used==want);CHECK(!memcmp(got,expected,want));CHECK(!memcmp(copy,p,sizeof(*p)+n));CHECK(fclose(f)==0);
 free(copy);free(expected);free(got);free(p);cases++;
}
int main(int argc,char **argv)
{
 CHECK(argc==2);if(!strcmp(argv[1],"false-oracle"))CHECK(0);
 if(!strcmp(argv[1],"matrix")){
  const size_t lens[]={2,3,5,257,32769,32770,65535};const unsigned codes[]={0,5,6,65535};
  for(size_t i=0;i<sizeof(lens)/sizeof(lens[0]);i++)for(size_t j=0;j<sizeof(codes)/sizeof(codes[0]);j++)for(unsigned level=0;level<7;level++)for(unsigned mode=0;mode<4;mode++)one(lens[i],codes[j],level,mode);
  printf("matrix OK cases=%u checks=%u\n",cases,checks);return 0;
 }
 if(!strcmp(argv[1],"stream-error")){
  unsigned char storage[7]={0};Dhcpv6Option *p=(Dhcpv6Option *)storage;p->length=htons(3);p->value[2]='X';
  FILE *f=fopen("/dev/full","w");CHECK(f!=NULL);CHECK(setvbuf(f,NULL,_IONBF,0)==0);FILE *saved=stderr;stderr=f;error_t result=dhcpv6DumpStatusCodeOption(p,0);stderr=saved;CHECK(result==NO_ERROR);CHECK(ferror(f));fclose(f);printf("stream-error observed checks=%u\n",checks);return 0;
 }
 CHECK(0);return 99;
}
