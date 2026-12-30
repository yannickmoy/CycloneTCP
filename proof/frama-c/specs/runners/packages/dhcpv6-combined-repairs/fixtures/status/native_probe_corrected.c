#include "core/net.h"
#include "dhcpv6/dhcpv6_debug.h"
#include "debug.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#if IPV6_SUPPORT != ENABLED || DHCPV6_TRACE_LEVEL != TRACE_LEVEL_DEBUG || NET_RTOS_SUPPORT != DISABLED
#error Required measured IPv6 DEBUG noRTOS profile
#endif
static unsigned checks;
#define CHECK(x) do { checks++; if(!(x)) { fprintf(stdout,"CHECK failed line %d: %s\n",__LINE__,#x); exit(40); } } while(0)
static Dhcpv6Option *makeOption(size_t n)
{
 Dhcpv6Option *p=malloc(sizeof(*p)+n);CHECK(p!=NULL);
 memset(p,0,sizeof(*p)+n);p->length=htons((uint16_t)n);
 return p;
}
int main(int argc,char **argv)
{
 CHECK(argc==2);
 if(!strcmp(argv[1],"false-oracle"))CHECK(0);
 if(!strcmp(argv[1],"rejected")){
  for(size_t n=0;n<2;n++){
   Dhcpv6Option *p=makeOption(n);
   CHECK(dhcpv6DumpStatusCodeOption(p,UINT_MAX)==ERROR_INVALID_OPTION);free(p);
  }
  printf("rejected OK checks=%u\n",checks);return 0;
 }
 int empty=!strcmp(argv[1],"empty");int bad=!strcmp(argv[1],"unterminated");
 CHECK(empty||bad||!strcmp(argv[1],"positive"));
 size_t n=empty?2:5;Dhcpv6Option *p=makeOption(n);
 if(n>2){p->value[2]='A';p->value[3]='B';p->value[4]=bad?'C':0;}
 FILE *f=tmpfile();CHECK(f!=NULL);FILE *saved=stderr;stderr=f;
 fprintf(stdout,"calling actual StatusCode payload=%zu mode=%s\n",n,argv[1]);fflush(stdout);
 error_t error=dhcpv6DumpStatusCodeOption(p,0);stderr=saved;
 if(empty||bad){fprintf(stdout,"unexpected original return %d\n",error);return 99;}
 CHECK(error==NO_ERROR);CHECK(fflush(f)==0);rewind(f);
 char output[256];size_t used=fread(output,1,sizeof(output)-1,f);output[used]=0;
 CHECK(!ferror(f));CHECK(!strcmp(output,"Status Code option (5 bytes)\r\n  Code = 0 (Success)\r\n  Message = AB\r\n"));
 CHECK(fclose(f)==0);free(p);printf("positive OK checks=%u\n",checks);return 0;
}
