#include "core/net.h"
#include <assert.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
error_t icmpv6SendErrorMessage(NetInterface *interface,uint8_t type,uint8_t code,uint32_t parameter,const NetBuffer *ipPacket,size_t ipPacketOffset) {
 (void)interface;(void)type;(void)code;(void)parameter;(void)ipPacket;(void)ipPacketOffset;
 fputs("EXCLUDED_ICMP_BACKEND\n",stderr);abort();
}
static NetBuffer *desc(unsigned count) {NetBuffer *b=malloc(sizeof(NetBuffer)+count*sizeof(ChunkDesc));assert(b);b->chunkCount=count;return b;}
static void early(void) {
 const size_t offsets[]={0,1,SIZE_MAX};NetBuffer *b=desc(0);unsigned n=0;
 for(unsigned i=0;i<3;i++){assert(ipv6SkipExtensionHeaders(b,offsets[i],NULL,NULL)==ERROR_INVALID_HEADER);n++;for(unsigned j=0;j<3;j++){assert(ipv6ParseOptions(NULL,b,SIZE_MAX,offsets[i],offsets[j],NULL)==ERROR_FAILURE);n++;}}
 free(b);b=desc(1);b->chunk[0].length=0;
 assert(ipv6SkipExtensionHeaders(b,0,NULL,NULL)==ERROR_INVALID_HEADER);assert(ipv6SkipExtensionHeaders(b,SIZE_MAX,NULL,NULL)==ERROR_INVALID_HEADER);
 assert(ipv6ParseOptions(NULL,b,SIZE_MAX,0,0,NULL)==ERROR_FAILURE);assert(ipv6ParseOptions(NULL,b,SIZE_MAX,0,SIZE_MAX,NULL)==ERROR_FAILURE);n+=4;free(b);assert(n==16);puts("EARLY target=16");
}
static void skip_matrix(void) {
 const uint8_t types[]={17,58,59,255};const unsigned lengths[]={39,40,41,64},starts[]={0,1,7};unsigned n=0;
 NetBuffer *b=desc(1);uint8_t *data=malloc(2200);assert(data);b->chunk[0].address=data;
 for(unsigned t=0;t<4;t++)for(unsigned l=0;l<4;l++)for(unsigned o=0;o<3;o++){
  memset(data,0,2200);data[starts[o]+6]=types[t];b->chunk[0].length=(uint16_t)(starts[o]+lengths[l]);uint8_t next=0xa5;size_t off=999;
  error_t r=ipv6SkipExtensionHeaders(b,starts[o],&next,&off);
  if(lengths[l]<40)assert(r==ERROR_INVALID_HEADER && next==0xa5 && off==999);else assert(r==NO_ERROR && next==types[t] && off==40);n++;
 }
 struct C {uint8_t type,len;unsigned extent;uint16_t frag;error_t result;size_t end;} cases[]={
 {0,0,48,0,NO_ERROR,48},{0,1,55,0,ERROR_INVALID_HEADER,999},{51,0,48,0,NO_ERROR,48},{51,1,52,0,NO_ERROR,52},
 {44,0,48,8,ERROR_NOT_FOUND,999},{44,0,48,0,NO_ERROR,48},{60,255,2088,0,NO_ERROR,2088},{0,0,47,0,ERROR_INVALID_HEADER,999},{0,0,56,0,NO_ERROR,56}};
 for(unsigned k=0;k<9;k++)for(unsigned o=0;o<2;o++){
  unsigned start=3*o;memset(data,0,2200);data[start+6]=cases[k].type;data[start+40]=17;data[start+41]=cases[k].len;data[start+42]=(uint8_t)(cases[k].frag>>8);data[start+43]=(uint8_t)cases[k].frag;
  if(k==8){data[start+40]=44;data[start+48]=17;}
  b->chunk[0].length=(uint16_t)(start+cases[k].extent);uint8_t next=0xa5;size_t off=999;assert(ipv6SkipExtensionHeaders(b,start,&next,&off)==cases[k].result);assert(off==cases[k].end);assert(next==(cases[k].result==NO_ERROR?17:0xa5));n++;
 }
 assert(n==66);free(data);free(b);puts("SKIP target=66");
}
static void options_matrix(void) {
 struct C {uint8_t type,len;unsigned count;size_t ipoff;error_t result;int alert;} cases[]={
 {0,0,1,SIZE_MAX,NO_ERROR,0},{1,0,1,0,ERROR_INVALID_LENGTH,0},{1,100,2,SIZE_MAX,NO_ERROR,0},{5,2,4,0,NO_ERROR,1},
 {5,2,1,0,ERROR_INVALID_LENGTH,0},{5,1,3,SIZE_MAX,NO_ERROR,0},{5,2,2,0,NO_ERROR,0},{2,0,2,0,NO_ERROR,0},
 {2,10,2,0,NO_ERROR,0},{64,0,1,0,ERROR_INVALID_OPTION,0},{2,0,2,SIZE_MAX,ERROR_FAILURE,0},{0,0,0,SIZE_MAX,NO_ERROR,0}};
 NetBuffer *b=desc(1);uint8_t *data=malloc(96);assert(data);b->chunk[0].address=data;b->chunk[0].length=96;unsigned n=0;
 for(unsigned k=0;k<12;k++)for(unsigned o=0;o<2;o++)for(unsigned a=0;a<2;a++){
  unsigned pos=40+8*o;memset(data,0,96);data[pos]=cases[k].type;data[pos+1]=cases[k].len;NetRxAncillary ancillary;memset(&ancillary,0x5a,sizeof ancillary);ancillary.routerAlert=FALSE;unsigned char before[sizeof ancillary];memcpy(before,&ancillary,sizeof ancillary);
  error_t r=ipv6ParseOptions(NULL,b,cases[k].ipoff,pos,cases[k].count,a?&ancillary:NULL);assert(r==cases[k].result);assert(ancillary.routerAlert==(a && cases[k].alert?TRUE:FALSE));
  if(a && cases[k].alert){NetRxAncillary expected;memcpy(&expected,before,sizeof expected);expected.routerAlert=TRUE;assert(memcmp(&expected,&ancillary,sizeof ancillary)==0);}else assert(memcmp(before,&ancillary,sizeof ancillary)==0);n++;
 }
 assert(n==48);free(data);free(b);puts("OPTIONS target=48");
}
static void partial(void) {
 NetBuffer *b=desc(1);uint8_t *data=malloc(64);assert(data);b->chunk[0].address=data;b->chunk[0].length=64;data[6]=17;uint8_t next;size_t off;assert(ipv6SkipExtensionHeaders(b,0,&next,&off)==NO_ERROR && next==17 && off==40);
 data[40]=1;data[41]=20;assert(ipv6ParseOptions(NULL,b,SIZE_MAX,40,2,NULL)==NO_ERROR);
 b->chunkCount=UINT_MAX;b->chunk[0].length=4;
 assert(ipv6SkipExtensionHeaders(b,0,NULL,NULL)==ERROR_INVALID_HEADER);assert(ipv6ParseOptions(NULL,b,SIZE_MAX,0,5,NULL)==ERROR_FAILURE);
 free(data);free(b);puts("PARTIAL outside_primary=4 initialized_reached_only=2 first_descriptor_early_break=2");
}
static void broader(void) {
 NetBuffer *b=desc(2);uint8_t *data=malloc(128);assert(data);memset(data,0,128);data[6]=17;b->chunk[0].address=data;b->chunk[0].length=40;b->chunk[1].address=data+40;b->chunk[1].length=24;uint8_t next;size_t off;
 assert(ipv6SkipExtensionHeaders(b,0,&next,&off)==NO_ERROR && off==40 && next==17);assert(ipv6ParseOptions(NULL,b,0,40,1,NULL)==NO_ERROR);
 b->chunkCount=1;b->chunk[0].length=64;off=0;assert(ipv6SkipExtensionHeaders(b,0,(uint8_t *)&off,&off)==NO_ERROR && off==40);
 assert(ipv6SkipExtensionHeaders(b,0,(uint8_t *)&b->chunkCount,&off)==NO_ERROR && b->chunkCount==17 && off==40);
 free(data);free(b);puts("BROADER target=4 outside=3 admitted_descriptor_alias=1");
}
static void helpers(void) {
 NetBuffer *b=desc(0);assert(netBufferAt(b,SIZE_MAX,SIZE_MAX)==NULL);assert(netBufferGetLength(b)==0);free(b);b=desc(1);uint8_t *data=malloc(16);assert(data);b->chunk[0].address=data;b->chunk[0].length=16;
 const size_t offsets[]={0,1,15,16,SIZE_MAX},lengths[]={0,1,2,16};unsigned calls=2;
 for(unsigned i=0;i<5;i++)for(unsigned j=0;j<4;j++){void *expected=offsets[i]<16 && lengths[j]<=16-offsets[i]?data+offsets[i]:NULL;assert(netBufferAt(b,offsets[i],lengths[j])==expected);calls++;}
 assert(netBufferGetLength(b)==16);calls++;assert(calls==23);free(data);free(b);puts("HELPERS direct=23");
}
int main(int argc,char **argv) {
 assert(argc==2);const char *mode=argv[1];
 if(!strcmp(mode,"early")){early();return 0;}if(!strcmp(mode,"skip")){skip_matrix();return 0;}if(!strcmp(mode,"options")){options_matrix();return 0;}if(!strcmp(mode,"partial")){partial();return 0;}if(!strcmp(mode,"broader")){broader();return 0;}if(!strcmp(mode,"helpers")){helpers();return 0;}
 if(!strcmp(mode,"direct-backend")){(void)icmpv6SendErrorMessage(NULL,0,0,0,NULL,0);}
 if(!strcmp(mode,"reached-all") || !strcmp(mode,"reached-unicast")){NetBuffer *b=desc(1);uint8_t *data=calloc(1,64);assert(data);data[40]=!strcmp(mode,"reached-all")?128:192;b->chunk[0].address=data;b->chunk[0].length=64;(void)ipv6ParseOptions(NULL,b,0,40,2,NULL);abort();}
 NetBuffer *b=desc(0);
 if(!strcmp(mode,"false-skip")){assert(ipv6SkipExtensionHeaders(b,SIZE_MAX,NULL,NULL)==ERROR_INVALID_HEADER);fputs("FALSE_SKIP\n",stderr);assert(0);}
 if(!strcmp(mode,"false-options")){assert(ipv6ParseOptions(NULL,b,SIZE_MAX,SIZE_MAX,SIZE_MAX,NULL)==ERROR_FAILURE);fputs("FALSE_OPTIONS\n",stderr);assert(0);}
 if(!strcmp(mode,"false-at")){assert(netBufferAt(b,SIZE_MAX,SIZE_MAX)==NULL);fputs("FALSE_AT\n",stderr);assert(0);}
 if(!strcmp(mode,"false-length")){assert(netBufferGetLength(b)==0);fputs("FALSE_LENGTH\n",stderr);assert(0);}free(b);return 2;
}
