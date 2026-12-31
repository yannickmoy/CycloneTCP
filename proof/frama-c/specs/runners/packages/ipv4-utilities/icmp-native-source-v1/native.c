#define _DEFAULT_SOURCE 1
#include <assert.h>
#include <inttypes.h>
#include <limits.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
#include "core/net.h"
#include "ipv4/icmp.h"
#include "debug.h"
_Static_assert(ICMP_TRACE_LEVEL==TRACE_LEVEL_DEBUG && NET_RTOS_SUPPORT==DISABLED,"Measured logging/backend");
_Static_assert(sizeof(IcmpEchoMessage)==8 && sizeof(IcmpErrorMessage)==8 && _Alignof(IcmpEchoMessage)==1 && _Alignof(IcmpErrorMessage)==1 && sizeof(size_t)==8 && CHAR_BIT==8,"Measured layout");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Measured byte order");
_Static_assert(_Generic(&icmpDumpEchoMessage,void(*)(const IcmpEchoMessage*):1,default:0),"Exact Echo declaration");
_Static_assert(_Generic(&icmpDumpErrorMessage,void(*)(const IcmpErrorMessage*):1,default:0),"Exact Error declaration");
static FILE *saved_stderr;
static char output[1024],expected[1024];
static unsigned total;
static void capture_begin(void){FILE *f=tmpfile();assert(f);assert(stderr==saved_stderr);stderr=f;}
static void capture_end(void){FILE *f=stderr;stderr=saved_stderr;assert(fflush(f)==0);long n=ftell(f);assert(n>=0&&(size_t)n<sizeof(output));rewind(f);assert(fread(output,1,(size_t)n,f)==(size_t)n);output[n]=0;assert(fclose(f)==0);}
static void append(const char *fmt,...){size_t n=strlen(expected);va_list a;va_start(a,fmt);int k=vsnprintf(expected+n,sizeof(expected)-n,fmt,a);va_end(a);assert(k>=0&&(size_t)k<sizeof(expected)-n);}
static unsigned get16(const uint8_t *p){return 256u*p[0]+p[1];}
static void invoke(unsigned target,const uint8_t *b){if(target==0)icmpDumpEchoMessage((const IcmpEchoMessage*)b);else icmpDumpErrorMessage((const IcmpErrorMessage*)b);}
static void oracle(unsigned target,const uint8_t *b){expected[0]=0;append("  Type = %u\r\n  Code = %u\r\n  Checksum = 0x%04X\r\n",(unsigned)b[0],(unsigned)b[1],get16(b+2));if(target==0)append("  Identifier = 0x%04X\r\n  Sequence Number = 0x%04X\r\n",get16(b+4),get16(b+6));else append("  Parameter = %u\r\n",(unsigned)b[4]);}
static void check(unsigned target,const uint8_t *b){size_t n=target?5:8;uint8_t before[8];memcpy(before,b,n);oracle(target,b);capture_begin();invoke(target,b);capture_end();assert(!strcmp(output,expected));assert(!memcmp(before,b,n));total++;}
static void positive(void){
 for(unsigned target=0;target<2;target++)for(unsigned first=0;first<256;first++)for(unsigned pattern=0;pattern<3;pattern++){
  size_t n=target?5:8;uint8_t *b=malloc(n);assert(b);for(unsigned k=0;k<n;k++)b[k]=(uint8_t)(pattern==0?0:pattern==1?255:k*13);b[0]=(uint8_t)first;check(target,b);free(b);
 }
 long page=sysconf(_SC_PAGESIZE);assert(page>0);uint8_t *p=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);
 for(unsigned target=0;target<2;target++){for(unsigned k=0;k<8;k++)p[k]=(uint8_t)(k+17);assert(mprotect(p,(size_t)page,PROT_READ)==0);check(target,p);assert(mprotect(p,(size_t)page,PROT_READ|PROT_WRITE)==0);}assert(munmap(p,(size_t)page)==0);
 uint8_t odd[9];for(unsigned k=0;k<9;k++)odd[k]=(uint8_t)k;check(0,odd+1);check(1,odd+1);
 IcmpEchoMessage echo={.type=8,.code=1,.checksum=HTONS(0x1234),.identifier=HTONS(0x5678),.sequenceNumber=HTONS(0x9ABC)};check(0,(const uint8_t*)&echo);
 IcmpErrorMessage error;error.type=12;error.code=1;error.checksum=HTONS(0x1234);error.parameter=255;check(1,(const uint8_t*)&error);
 assert(total==1542);puts("POSITIVE=1542 MATRIX=1536 READONLY=2 UNALIGNED=2 TYPED=2");
}
static void control(unsigned mode){
 if(mode==1){icmpDumpEchoMessage(NULL);}
 else if(mode==2){icmpDumpErrorMessage(NULL);}
 else if(mode==3){void *p=calloc(1,7);assert(p);icmpDumpEchoMessage(p);free(p);}
 else if(mode==4){void *p=calloc(1,4);assert(p);icmpDumpErrorMessage(p);free(p);}
 else if(mode==5){void *p=calloc(1,8);assert(p);volatile uintptr_t saved=(uintptr_t)p;free(p);icmpDumpEchoMessage((const IcmpEchoMessage*)saved);}
 else if(mode==6){void *p=calloc(1,5);assert(p);volatile uintptr_t saved=(uintptr_t)p;free(p);icmpDumpErrorMessage((const IcmpErrorMessage*)saved);}
 else if(mode==7){uint8_t b[8]={8,0,0x12,0x34};capture_begin();invoke(0,b);capture_end();assert(strstr(output,"Checksum = 0x3412\r\n")&&"FALSE_BYTE_ORDER");}
 else if(mode==8){uint8_t b[8]={3,0,0,0,1,2,3,4};capture_begin();invoke(1,b);capture_end();assert(strstr(output,"Parameter = 16909060\r\n")&&"FALSE_PARAMETER_WIDTH");}
 else if(mode==9){uint8_t b[8]={0},before[8]={0};capture_begin();invoke(0,b);capture_end();assert(memcmp(b,before,8)&&"FALSE_INPUT_MUTATION");}
 else if(mode==10){uint8_t b[8]={0};capture_begin();invoke(0,b);capture_end();assert(!strstr(output,"Sequence Number")&&"FALSE_FIELD_OMISSION");}
 else abort();
 fputs("CONTROL_RETURNED\n",saved_stderr);exit(99);
}
int main(int argc,char **argv){saved_stderr=stderr;if(argc==2)control((unsigned)strtoul(argv[1],NULL,10));else{assert(argc==1);positive();}return 0;}
