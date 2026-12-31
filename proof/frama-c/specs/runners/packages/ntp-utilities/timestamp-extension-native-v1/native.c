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
#include "ntp/ntp_debug.h"
_Static_assert(NTP_TRACE_LEVEL==TRACE_LEVEL_DEBUG && NET_RTOS_SUPPORT==DISABLED,"Measured logging/backend");
_Static_assert(sizeof(NtpTimestamp)==8 && sizeof(NtpExtension)==4 && sizeof(NtpNtsAeadExtension)==8 && sizeof(size_t)==8 && CHAR_BIT==8,"Measured layout");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Measured byte order");
_Static_assert(_Generic(&ntpDumpTimestamp,void(*)(const NtpTimestamp*):1,default:0),"Exact timestamp declaration");
_Static_assert(_Generic(&ntpDumpExtension,void(*)(const NtpExtension*,size_t):1,default:0),"Exact extension declaration");
static FILE *saved_stderr;
static char output[8192],expected[8192];
static unsigned total;
static void capture_begin(void){FILE *f=tmpfile();assert(f);assert(stderr==saved_stderr);stderr=f;}
static void capture_end(void){FILE *f=stderr;stderr=saved_stderr;assert(fflush(f)==0);long n=ftell(f);assert(n>=0&&(size_t)n<sizeof(output));rewind(f);assert(fread(output,1,(size_t)n,f)==(size_t)n);output[n]=0;assert(fclose(f)==0);}
static void append(const char *fmt,...){size_t n=strlen(expected);va_list a;va_start(a,fmt);int k=vsnprintf(expected+n,sizeof(expected)-n,fmt,a);va_end(a);assert(k>=0&&(size_t)k<sizeof(expected)-n);}
static void put16(uint8_t *p,unsigned n){p[0]=(uint8_t)(n/256);p[1]=(uint8_t)n;}
static void array_oracle(const uint8_t *p,size_t n,const char *prefix){for(size_t k=0;k<n;k++){if(k%16==0)append("%s",prefix);append("%02X ",p[k]);if(k%16==15||k+1==n)append("\r\n");}}
static const char *name(unsigned type){switch(type){case 2:return "No-Operation Request";case 0x104:return "Unique Identifier";case 0x204:return "NTS Cookie";case 0x304:return "NTS Cookie Placeholder";case 0x404:return "NTS Authenticator and Encrypted Extension Fields";case 0x8002:return "No-Operation Response";case 0xC002:return "No-Operation Error Response";default:return NULL;}}
static void heading(unsigned type,size_t n){const char *s=name(type);if(s)append("  %s Extension (%zu bytes)\r\n",s,n);else append("  Extension %u (%zu bytes)\r\n",type,n);}
static void check_timestamp(const NtpTimestamp *p,uint32_t a,uint32_t b){NtpTimestamp before;memcpy(&before,p,sizeof(before));expected[0]=0;append("    Seconds = %"PRIu32"\r\n    Fraction = %"PRIu32"\r\n",a,b);capture_begin();ntpDumpTimestamp(p);capture_end();assert(!strcmp(output,expected));assert(!memcmp(p,&before,sizeof(before)));total++;}
static void check_extension(const uint8_t *p,size_t allocated,size_t n){uint8_t before[128];assert(allocated<=sizeof(before));if(allocated)memcpy(before,p,allocated);capture_begin();ntpDumpExtension((const NtpExtension*)p,n);capture_end();assert(!strcmp(output,expected));if(allocated)assert(!memcmp(p,before,allocated));total++;}
static void structural(size_t allocated,size_t n,unsigned nonce,unsigned cipher){uint8_t *b=malloc(allocated);assert(b);memset(b,0xA5,allocated);put16(b,0x404);if(allocated>=8){put16(b+4,nonce);put16(b+6,cipher);}expected[0]=0;heading(0x404,n);if(n>=8&&n>=8+(size_t)nonce+cipher){append("    Nonce Length = %u\r\n    Ciphertext Length = %u\r\n    Nonce (%u bytes)\r\n",nonce,cipher,nonce);array_oracle(b+8,nonce,"      ");append("    Ciphertext (%u bytes)\r\n",cipher);array_oracle(b+8+nonce,cipher,"      ");}check_extension(b,allocated,n);free(b);}
static void positive(void){
 const uint32_t values[]={0,1,255,256,65535,0x01020304,0x80000000,UINT32_MAX};
 for(unsigned a=0;a<8;a++)for(unsigned b=0;b<8;b++){NtpTimestamp t={htonl(values[a]),htonl(values[b])};check_timestamp(&t,values[a],values[b]);}
 for(size_t n=0;n<4;n++){expected[0]=0;check_extension(NULL,0,n);}
 const unsigned types[]={2,0x104,0x204,0x304,0x8002,0xC002,0x9999,0xFFFF};const size_t sizes[]={4,5,7,20,21,68};
 for(unsigned t=0;t<8;t++)for(unsigned z=0;z<6;z++)for(unsigned ignored=0;ignored<2;ignored++){size_t n=sizes[z];uint8_t *b=malloc(n);assert(b);put16(b,types[t]);put16(b+2,ignored?65535:0);for(size_t k=4;k<n;k++)b[k]=(uint8_t)(0xA0+k);expected[0]=0;heading(types[t],n);array_oracle(b+4,n-4,"    ");check_extension(b,n,n);free(b);}
 for(size_t n=4;n<8;n++)structural(n,n,0,0);
 structural(8,8,1,0);structural(8,8,65535,65535);structural(10,10,1,2);
 structural(8,8,0,0);structural(11,11,1,2);structural(16,16,1,2);structural(8,SIZE_MAX,0,0);
 long page=sysconf(_SC_PAGESIZE);assert(page>0);uint8_t *p=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(p!=MAP_FAILED);NtpTimestamp t={htonl(1),htonl(UINT32_MAX)};memcpy(p,&t,8);assert(mprotect(p,(size_t)page,PROT_READ)==0);check_timestamp((NtpTimestamp*)p,1,UINT32_MAX);assert(mprotect(p,(size_t)page,PROT_READ|PROT_WRITE)==0);p[0]=p[1]=0x99;p[2]=p[3]=0xFF;p[4]=0xA1;assert(mprotect(p,(size_t)page,PROT_READ)==0);expected[0]=0;heading(0x9999,5);array_oracle(p+4,1,"    ");check_extension(p,5,5);assert(munmap(p,(size_t)page)==0);
 {NtpHeader h;memset(&h,0,sizeof(h));NtpHeader before=h;capture_begin();ntpDumpPacket(&h,sizeof(h));capture_end();unsigned count=0;for(char *s=output;(s=strstr(s,"    Seconds = 0\r\n    Fraction = 0\r\n"))!=NULL;s++)count++;assert(count==4);assert(!memcmp(&h,&before,sizeof(h)));total++;}
 {uint8_t b[]={0,2,0,4,0x99,0x99,0,5,0xA1},before[9];memcpy(before,b,9);expected[0]=0;heading(2,4);heading(0x9999,5);array_oracle(b+8,1,"    ");capture_begin();ntpDumpExtensions(b,9);capture_end();assert(!strcmp(output,expected));assert(!memcmp(b,before,9));total++;}
 assert(total==179);puts("POSITIVE=179 TIMESTAMP=64 SHORT=4 EXTENSION=96 STRUCTURAL=11 READONLY=2 CALLER=2");
}
static void control(unsigned mode){
 if(mode==1){ntpDumpTimestamp(NULL);}
 else if(mode==2){void *p=calloc(1,1);assert(p);ntpDumpTimestamp(p);free(p);}
 else if(mode==3){ntpDumpExtension(NULL,4);}
 else if(mode==4){void *p=calloc(1,1);assert(p);ntpDumpExtension(p,4);free(p);}
 else if(mode==5){uint8_t *p=malloc(4);assert(p);memset(p,0,4);put16(p,0x9999);ntpDumpExtension((NtpExtension*)p,5);free(p);}
 else if(mode==6){uint8_t *p=calloc(1,8);assert(p);put16(p,0x404);put16(p+4,1);ntpDumpExtension((NtpExtension*)p,9);free(p);}
 else if(mode==7){capture_begin();ntpDumpExtension(NULL,3);capture_end();assert(output[0]&&"FALSE_SHORT_OUTPUT");}
 else if(mode==8){NtpTimestamp t={htonl(1),0};capture_begin();ntpDumpTimestamp(&t);capture_end();assert(strstr(output,"Seconds = 16777216")&&"FALSE_TIMESTAMP_BYTEORDER");}
 else if(mode==9){NtpExtension e={htons(0x9999),htons(65535)};capture_begin();ntpDumpExtension(&e,4);capture_end();assert(strstr(output,"65535 bytes")&&"FALSE_ENCODED_LENGTH_EFFECT");}
 else if(mode==10){NtpTimestamp t={htonl(1),0},before=t;capture_begin();ntpDumpTimestamp(&t);capture_end();assert(memcmp(&t,&before,sizeof(t))&&"FALSE_INPUT_MUTATION");}
 else abort();
 fputs("CONTROL_RETURNED\n",saved_stderr);exit(99);
}
int main(int argc,char **argv){saved_stderr=stderr;if(argc==2)control((unsigned)strtoul(argv[1],NULL,10));else{assert(argc==1);positive();}return 0;}
