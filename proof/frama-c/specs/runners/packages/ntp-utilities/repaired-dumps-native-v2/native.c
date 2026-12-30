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
#include "sntp/sntp_client_misc.h"

_Static_assert(NTP_TRACE_LEVEL == TRACE_LEVEL_DEBUG, "Real NTP logging enabled");
_Static_assert(NET_RTOS_SUPPORT == DISABLED && SNTP_CLIENT_SUPPORT == ENABLED, "Measured caller/backend");
_Static_assert(sizeof(NtpHeader)==48 && sizeof(NtpExtension)==4 && sizeof(size_t)==8 && CHAR_BIT==8, "Measured layout");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__, "Measured byte order");
_Static_assert(_Generic(&ntpDumpPacket,void(*)(const NtpHeader*,size_t):1,default:0), "Exact packet declaration");
_Static_assert(_Generic(&ntpDumpExtensions,void(*)(const uint8_t*,size_t):1,default:0), "Exact extensions declaration");
_Static_assert(_Generic(&sntpClientCheckResponse,error_t(*)(SntpClientContext*,const IpAddr*,uint16_t,const uint8_t*,size_t):1,default:0), "Exact caller declaration");

static FILE *saved_stderr;
static char output[8192], expected[8192];
static unsigned total;

static void capture_begin(void)
{
   FILE *stream=tmpfile();
   assert(stream);
   assert(stderr==saved_stderr);
   stderr=stream;
}
static void capture_end(void)
{
   FILE *stream=stderr;
   stderr=saved_stderr;
   assert(fflush(stream)==0);
   long length=ftell(stream);
   assert(length>=0 && (size_t)length<sizeof(output));
   rewind(stream);
   assert(fread(output,1,(size_t)length,stream)==(size_t)length);
   output[length]='\0';
   assert(fclose(stream)==0);
}
static void append(const char *format,...)
{
   size_t n=strlen(expected);
   va_list args;
   va_start(args,format);
   int length=vsnprintf(expected+n,sizeof(expected)-n,format,args);
   va_end(args);
   assert(length>=0 && (size_t)length<sizeof(expected)-n);
}
static void put16(uint8_t *p,unsigned n) { p[0]=(uint8_t)(n/256); p[1]=(uint8_t)n; }
static void put32(uint8_t *p,uint32_t n) { for(unsigned k=0;k<4;k++)p[k]=(uint8_t)(n/(UINT32_C(1)<<(24-8*k))); }
static uint32_t be32(const uint8_t *p) { uint32_t n=0; for(unsigned k=0;k<4;k++)n=n*256+p[k]; return n; }
static void base_packet(uint8_t b[48])
{
   memset(b,0,48);b[0]=(4U<<3)|4U;b[1]=1;b[3]=(uint8_t)-7;
   put32(b+4,0x01020304);put32(b+8,0x11223344);memcpy(b+12,"ABCD",4);
   for(unsigned k=0;k<8;k++)put32(b+16+4*k,k+1);
}
static void packet_oracle(const uint8_t b[48])
{
   static const char *li[]={"no warning","last minute has 61 seconds","last minute has 59 seconds","alarm condition"};
   static const char *mode[]={"Unknown","symmetric active","symmetric passive","client","server","broadcast","Unknown","Unknown"};
   unsigned leap=b[0]/64, version=(b[0]/8)%8, m=b[0]%8;
   expected[0]=0;
   append("  Leap indicator = %u (%s)\r\n",leap,li[leap]);
   append("  Version Number = %u (%s)\r\n",version,version==3?"NTPv3":version==4?"NTPv4":"Unknown");
   append("  Mode = %u (%s)\r\n",m,mode[m]);
   if(m==4)append("  Stratum = %u (%s)\r\n",b[1],b[1]==0?"kiss-of-death message":b[1]==1?"primary":b[1]<=15?"secondary":"Unknown");
   else append("  Stratum = %u\r\n",b[1]);
   if(b[2]<32){uint64_t seconds=1;for(unsigned k=0;k<b[2];k++)seconds*=2;append("  Poll = %u (%" PRIu64 "s)\r\n",b[2],seconds);}
   else append("  Poll = %u (2^%us)\r\n",b[2],b[2]);
   append("  Precision = %d\r\n",b[3]<128?(int)b[3]:(int)b[3]-256);
   append("  Root Delay = %" PRIu32 "\r\n",be32(b+4));
   append("  Root Dispersion = %" PRIu32 "\r\n",be32(b+8));
   if(m==4 && b[1]<=1)append("  Reference Identifier = '%c%c%c%c'\r\n",b[12],b[13],b[14],b[15]);
   else append("  Reference Identifier = %" PRIu32 "\r\n",(uint32_t)b[12]+((uint32_t)b[13]<<8)+((uint32_t)b[14]<<16)+((uint32_t)b[15]<<24));
   static const char *labels[]={"ReferenceTimestamp","Originate Timestamp","Receive Timestamp","Transmit Timestamp"};
   for(unsigned k=0;k<4;k++){append("  %s\r\n",labels[k]);append("    Seconds = %" PRIu32 "\r\n",be32(b+16+8*k));append("    Fraction = %" PRIu32 "\r\n",be32(b+20+8*k));}
}
static void check_packet(const uint8_t b[48])
{
   NtpHeader h;memcpy(&h,b,48);packet_oracle(b);
   capture_begin();ntpDumpPacket(&h,48);capture_end();
   assert(strcmp(output,expected)==0);assert(memcmp(&h,b,48)==0);total++;
}
static void check_extensions(const uint8_t *p,size_t length,const char *wanted)
{
   uint8_t copy[128];assert(length<=sizeof(copy));if(length)memcpy(copy,p,length);
   capture_begin();ntpDumpExtensions(p,length);capture_end();assert(strcmp(output,wanted)==0);
   if(length) { assert(memcmp(p,copy,length)==0); }
   total++;
}
static void array_oracle(const uint8_t *p,size_t n,const char *prefix)
{
   for(size_t k=0;k<n;k++){if(k%16==0)append("%s",prefix);append("%02X ",p[k]);if(k%16==15||k+1==n)append("\r\n");}
}
static void positive(void)
{
   for(size_t n=0;n<4;n++){capture_begin();ntpDumpExtensions(NULL,n);capture_end();assert(!output[0]);total++;}
   for(size_t n=0;n<48;n++){capture_begin();ntpDumpPacket(NULL,n);capture_end();assert(!output[0]);total++;}
   const unsigned bad[]={0,1,2,3,5,65535};
   for(unsigned k=0;k<6;k++){uint8_t b[4]={0xA5,0xA5,0,0};put16(b+2,bad[k]);check_extensions(b,4,"");}
   const char *empty="  Extension 39321 (4 bytes)\r\n";
   for(size_t tail=0;tail<4;tail++){uint8_t *p=calloc(1,4+tail);assert(p);p[0]=p[1]=0x99;p[3]=4;check_extensions(p,4+tail,empty);free(p);}
   for(unsigned k=0;k<6;k++){uint8_t b[8]={0x99,0x99,0,4,0xA5,0xA5,0,0};put16(b+6,bad[k]);check_extensions(b,8,empty);}
   {const uint8_t b[8]={0x99,0x99,0,4,0x99,0x99,0,4};check_extensions(b,8,"  Extension 39321 (4 bytes)\r\n  Extension 39321 (4 bytes)\r\n");}
   const size_t lengths[]={1,3,16,17};
   for(unsigned k=0;k<4;k++){uint8_t b[21]={0x99,0x99,0,0};size_t n=lengths[k];put16(b+2,(unsigned)n+4);for(size_t z=0;z<n;z++)b[4+z]=(uint8_t)(0xA1+z);expected[0]=0;append("  Extension 39321 (%zu bytes)\r\n",n+4);array_oracle(b+4,n,"    ");check_extensions(b,n+4,expected);}
   for(unsigned k=0;k<3;k++){
      uint8_t b[11]={4,4,0,8,0,0,0,0,0xA1,0xB2,0xC3};size_t n=k==1?11:8;put16(b+2,(unsigned)n);
      if(k==1){put16(b+4,1);put16(b+6,2);}if(k==2){put16(b+4,65535);put16(b+6,65535);}
      expected[0]=0;append("  NTS Authenticator and Encrypted Extension Fields Extension (%zu bytes)\r\n",n);
      if(k<2){unsigned a=k==1?1:0,c=k==1?2:0;append("    Nonce Length = %u\r\n    Ciphertext Length = %u\r\n    Nonce (%u bytes)\r\n",a,c,a);array_oracle(b+8,a,"      ");append("    Ciphertext (%u bytes)\r\n",c);array_oracle(b+8+a,c,"      ");}
      check_extensions(b,n,expected);
   }
   {const uint8_t b[4]={0,2,0,4};check_extensions(b,4,"  No-Operation Request Extension (4 bytes)\r\n");}
   {NtpExtension e;e.fieldType=HTONS(0x9999);e.length=HTONS(65535);capture_begin();ntpDumpExtension(&e,4);capture_end();assert(strcmp(output,empty)==0);total++;}
   for(unsigned poll=0;poll<256;poll++){uint8_t b[48];base_packet(b);b[2]=(uint8_t)poll;check_packet(b);}
   for(unsigned version=0;version<8;version++){uint8_t b[48];base_packet(b);b[0]=(uint8_t)((version<<3)|4);check_packet(b);}
   for(unsigned mode=0;mode<8;mode++){uint8_t b[48];base_packet(b);b[0]=(uint8_t)((4<<3)|mode);check_packet(b);}
   for(unsigned li=0;li<4;li++){uint8_t b[48];base_packet(b);b[0]|=(uint8_t)(li<<6);check_packet(b);}
   const unsigned strata[]={0,1,2,15,16,255};
   for(unsigned k=0;k<6;k++){uint8_t b[48];base_packet(b);b[1]=(uint8_t)strata[k];check_packet(b);}
   long page=sysconf(_SC_PAGESIZE);assert(page>=48);
   uint8_t *ro=mmap(NULL,(size_t)page,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);assert(ro!=MAP_FAILED);
   base_packet(ro);packet_oracle(ro);assert(mprotect(ro,(size_t)page,PROT_READ)==0);capture_begin();ntpDumpPacket((const NtpHeader*)ro,48);capture_end();assert(strcmp(output,expected)==0);total++;
   assert(mprotect(ro,(size_t)page,PROT_READ|PROT_WRITE)==0);const uint8_t ext[]={0x99,0x99,0,7,0xA1,0xB2,0xC3};memcpy(ro,ext,sizeof(ext));assert(mprotect(ro,(size_t)page,PROT_READ)==0);check_extensions(ro,sizeof(ext),"  Extension 39321 (7 bytes)\r\n    A1 B2 C3 \r\n");assert(munmap(ro,(size_t)page)==0);
   capture_begin();error_t e=sntpClientCheckResponse(NULL,NULL,0,NULL,47);capture_end();assert(e==ERROR_INVALID_MESSAGE&&!output[0]);total++;
   for(unsigned valid=0;valid<2;valid++){
      SntpClientContext c;memset(&c,0,sizeof(c));c.serverIpAddr.length=sizeof(Ipv4Addr);c.serverIpAddr.ipv4Addr=HTONL(0xE0000001);c.serverPort=123;
      if(valid){c.message[0]=(4<<3)|4;c.message[1]=2;put32(c.message+40,1);}
      SntpClientContext before=c;packet_oracle(c.message);capture_begin();e=sntpClientCheckResponse(&c,NULL,123,NULL,48);capture_end();assert(e==(valid?NO_ERROR:ERROR_INVALID_MESSAGE));assert(strcmp(output,expected)==0);assert(memcmp(&c,&before,sizeof(c))==0);total++;
   }
   assert(total==365);
   printf("POSITIVE=%u SHORT=52 INVALID=12 TAILS=4 SEQUENCE=1 VALUES=4 STRUCTURAL=3 KNOWN=1 DIRECT=1 POLL=256 FIELDS=26 READONLY=2 CALLER=3\n",total);
}
static void controls(unsigned mode)
{
   if(mode==1)ntpDumpExtensions(NULL,4);
   if(mode==2){uint8_t*p=malloc(1);assert(p);ntpDumpExtensions(p,4);}
   if(mode==3)ntpDumpPacket(NULL,48);
   if(mode==4){uint8_t*p=malloc(1);assert(p);p[0]=0;ntpDumpPacket((const NtpHeader*)p,48);}
   if(mode==5){uint8_t*p=calloc(1,48);assert(p);ntpDumpPacket((const NtpHeader*)p,52);}
   if(mode==6){uint8_t*p=calloc(1,4);assert(p);p[3]=4;volatile uintptr_t saved=(uintptr_t)p;free(p);ntpDumpExtensions((const uint8_t*)saved,4);}
   if(mode==7){capture_begin();ntpDumpExtensions(NULL,3);capture_end();assert(output[0]&&"FALSE_SHORT_OUTPUT");}
   if(mode==8){NtpHeader h={0};h.poll=255;capture_begin();ntpDumpPacket(&h,48);capture_end();assert(strstr(output,"(0s)")&&"FALSE_POLL_WRAP");}
   if(mode==9){const uint8_t b[5]={0x99,0x99,0,4,0};capture_begin();ntpDumpExtensions(b,5);capture_end();const char*p=strstr(output,"Extension");assert(p);assert(strstr(p+1,"Extension")&&"FALSE_TRAILING_HEADER");}
   if(mode==10){NtpHeader h={0};uint8_t before[48];memcpy(before,&h,48);capture_begin();ntpDumpPacket(&h,48);capture_end();assert(memcmp(before,&h,48)!=0&&"FALSE_INPUT_MUTATION");}
   fprintf(stderr,"CONTROL_RETURNED %u\n",mode);exit(99);
}
int main(int argc,char **argv)
{
   saved_stderr=stderr;
   if(argc==2){controls((unsigned)strtoul(argv[1],NULL,10));return 99;}
   assert(argc==1);positive();return 0;
}
