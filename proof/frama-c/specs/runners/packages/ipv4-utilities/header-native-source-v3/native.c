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
#include "ipv4/ipv4.h"
#include "debug.h"
_Static_assert(IPV4_TRACE_LEVEL==TRACE_LEVEL_DEBUG && NET_RTOS_SUPPORT==DISABLED,"Measured logging/backend");
_Static_assert(sizeof(Ipv4Header)==20 && _Alignof(Ipv4Header)==1 && sizeof(size_t)==8 && CHAR_BIT==8,"Measured layout");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Measured byte order");
_Static_assert(_Generic(&ipv4DumpHeader,void(*)(const Ipv4Header*):1,default:0),"Exact logger declaration");
_Static_assert(_Generic(&ipv4AddrToString,char_t*(*)(Ipv4Addr,char_t*):1,default:0),"Exact formatter declaration");
static FILE *saved_stderr;
static char output[2048],expected[2048];
static unsigned total;
static void capture_begin(void){FILE *f=tmpfile();assert(f);assert(stderr==saved_stderr);stderr=f;}
static void capture_end(void){FILE *f=stderr;stderr=saved_stderr;assert(fflush(f)==0);long n=ftell(f);assert(n>=0&&(size_t)n<sizeof(output));rewind(f);assert(fread(output,1,(size_t)n,f)==(size_t)n);output[n]=0;assert(fclose(f)==0);}
static void append(const char *fmt,...){size_t n=strlen(expected);va_list a;va_start(a,fmt);int k=vsnprintf(expected+n,sizeof(expected)-n,fmt,a);va_end(a);assert(k>=0&&(size_t)k<sizeof(expected)-n);}
static unsigned get16(const uint8_t *p){return 256u*p[0]+p[1];}
static void oracle(const uint8_t *b){
 expected[0]=0;append("  Version = %u\r\n  Header Length = %u\r\n  Type Of Service = %u\r\n",(unsigned)b[0]/16,(unsigned)b[0]%16,(unsigned)b[1]);
 append("  Total Length = %u\r\n  Identification = %u\r\n  Flags = 0x%01X\r\n  Fragment Offset = %u\r\n",get16(b+2),get16(b+4),get16(b+6)/8192,get16(b+6)%8192);
 append("  Time To Live = %u\r\n  Protocol = %u\r\n  Header Checksum = 0x%04X\r\n",(unsigned)b[8],(unsigned)b[9],get16(b+10));
 append("  Src Addr = %u.%u.%u.%u\r\n  Dest Addr = %u.%u.%u.%u\r\n",(unsigned)b[12],(unsigned)b[13],(unsigned)b[14],(unsigned)b[15],(unsigned)b[16],(unsigned)b[17],(unsigned)b[18],(unsigned)b[19]);
}
static void check(const uint8_t *b){uint8_t before[20];memcpy(before,b,20);oracle(b);capture_begin();ipv4DumpHeader((const Ipv4Header*)b);capture_end();assert(!strcmp(output,expected));assert(!memcmp(before,b,20));total++;}
static void positive(void){
 for(unsigned first=0;first<256;first++)for(unsigned pattern=0;pattern<3;pattern++){
  uint8_t *b=malloc(20);assert(b);for(unsigned k=0;k<20;k++)b[k]=(uint8_t)(pattern==0?0:pattern==1?255:k*13);b[0]=(uint8_t)first;check(b);free(b);
 }
 long page=sysconf(_SC_PAGESIZE);assert(page>0);uint8_t *p=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);
 for(unsigned n=0;n<2;n++){for(unsigned k=0;k<20;k++)p[k]=(uint8_t)(k+17*n);p[0]=(uint8_t)(n?0x4F:0x45);assert(mprotect(p,(size_t)page,PROT_READ)==0);check(p);assert(mprotect(p,(size_t)page,PROT_READ|PROT_WRITE)==0);}assert(munmap(p,(size_t)page)==0);
 uint8_t odd[21];for(unsigned k=0;k<21;k++)odd[k]=(uint8_t)k;check(odd+1);
 unsigned helper=0;const uint8_t addresses[][4]={{0,0,0,0},{255,255,255,255},{1,2,3,4},{192,168,250,10}};
 for(unsigned k=0;k<4;k++)for(unsigned dst=0;dst<2;dst++){Ipv4Addr a;char s[16],ref[16];memcpy(&a,addresses[k],4);int n=snprintf(ref,sizeof(ref),"%u.%u.%u.%u",(unsigned)addresses[k][0],(unsigned)addresses[k][1],(unsigned)addresses[k][2],(unsigned)addresses[k][3]);assert(n>0&&n<16);char *r=ipv4AddrToString(a,dst?s:NULL);assert(r&&(!dst||r==s));assert(!strcmp(r,ref));helper++;}
 assert(total==771&&helper==8);puts("POSITIVE=779 HEADER=771 MATRIX=768 READONLY=2 UNALIGNED=1 FORMATTER=8");
}
static void control(unsigned mode){
 if(mode==1){ipv4DumpHeader(NULL);}
 else if(mode==2){void *p=calloc(1,1);assert(p);ipv4DumpHeader(p);free(p);}
 else if(mode==3){void *p=calloc(1,19);assert(p);ipv4DumpHeader(p);free(p);}
 else if(mode==4){void *p=calloc(1,20);assert(p);volatile uintptr_t saved=(uintptr_t)p;free(p);ipv4DumpHeader((const Ipv4Header*)saved);}
 else if(mode==5){uint8_t b[20]={0x45,0,0,20};capture_begin();ipv4DumpHeader((Ipv4Header*)b);capture_end();assert(strstr(output,"Total Length = 5120\r\n")&&"FALSE_BYTE_ORDER");}
 else if(mode==6){uint8_t b[20]={0x45};capture_begin();ipv4DumpHeader((Ipv4Header*)b);capture_end();assert(strstr(output,"Version = 5\r\n")&&"FALSE_BITFIELD_ORDER");}
 else if(mode==7){uint8_t b[20]={0},before[20]={0};capture_begin();ipv4DumpHeader((Ipv4Header*)b);capture_end();assert(memcmp(b,before,20)&&"FALSE_INPUT_MUTATION");}
 else if(mode==8){char *r=ipv4AddrToString(IPV4_ADDR(1,2,3,4),NULL);assert(!strcmp(r,"1.2.3.4"));(void)ipv4AddrToString(IPV4_ADDR(5,6,7,8),NULL);assert(!strcmp(r,"1.2.3.4")&&"FALSE_STATIC_PERSISTENCE");}
 else abort();
 fputs("CONTROL_RETURNED\n",saved_stderr);exit(99);
}
int main(int argc,char **argv){saved_stderr=stderr;if(argc==2)control((unsigned)strtoul(argv[1],NULL,10));else{assert(argc==1);positive();}return 0;}
