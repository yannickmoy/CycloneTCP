#include "core/net.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

error_t icmpv6SendErrorMessage(NetInterface *interface, uint8_t type,
   uint8_t code, uint32_t parameter, const NetBuffer *packet, size_t offset)
{
   (void)interface; (void)type; (void)code; (void)parameter;
   (void)packet; (void)offset;
   fputs("EXCLUDED_ICMP_BACKEND\n", stderr);
   abort();
}
static NetBuffer *descriptor(unsigned count)
{
   NetBuffer *p=malloc(sizeof(NetBuffer)+count*sizeof(ChunkDesc));
   assert(p);p->chunkCount=count;return p;
}
static error_t call(unsigned family, NetBuffer *p, size_t ipoff,
   size_t *off, size_t *next, NetRxAncillary *anc)
{
   return family ? ipv6ParseDestOptHeader(NULL,p,ipoff,off,next) :
      ipv6ParseHopByHopOptHeader(NULL,p,ipoff,off,next,anc);
}
static void early(void)
{
   const size_t offsets[]={0,1,39,40,SIZE_MAX};unsigned n=0;
   for(unsigned count=0;count<2;count++) {
      NetBuffer *p=descriptor(count);
      if(count) p->chunk[0].length=0;
      for(unsigned i=0;i<5;i++) for(unsigned family=0;family<2;family++) {
         const size_t off=offsets[i];
         assert(call(family,p,SIZE_MAX,(size_t *)&off,NULL,NULL)==ERROR_FAILURE);
         assert(off==offsets[i]);n++;
      }
      free(p);
   }
   NetBuffer *p=descriptor(1);p->chunk[0].length=1;
   const size_t starts[]={0,1,SIZE_MAX};
   for(unsigned i=0;i<3;i++) for(unsigned family=0;family<2;family++) {
      const size_t off=starts[i];
      assert(call(family,p,0,(size_t *)&off,NULL,NULL)==ERROR_FAILURE);
      assert(off==starts[i]);n++;
   }
   free(p);assert(n==26);puts("EARLY target=26");
}
static void capacity(void)
{
   const uint8_t sizes[]={0,1,2,255};
   const unsigned starts[]={0,7,40},remaining[]={2,3,7};unsigned n=0;
   for(unsigned k=0;k<4;k++) for(unsigned s=0;s<3;s++)
   for(unsigned r=0;r<3;r++) for(unsigned family=0;family<2;family++) {
      NetBuffer *p=descriptor(1);uint8_t *bytes=malloc(64);assert(bytes);
      const size_t off=starts[s];p->chunk[0].length=(uint16_t)(off+remaining[r]);
      p->chunk[0].address=bytes;bytes[off+1]=sizes[k];
      assert(call(family,p,SIZE_MAX,(size_t *)&off,NULL,NULL)==ERROR_FAILURE);
      assert(off==starts[s] && p->chunkCount==1 && p->chunk[0].address==bytes);
      assert(p->chunk[0].length==off+remaining[r] && bytes[off+1]==sizes[k]);
      n++;free(bytes);free(p);
   }
   assert(n==72);puts("CAPACITY target=72 initialized_hdrExtLen_only=72");
}
static void active(void)
{
   unsigned n=0;
   for(unsigned k=0;k<4;k++) for(unsigned pos=40;pos<=48;pos+=8)
   for(unsigned family=0;family<2;family++) {
      NetBuffer *p=descriptor(1);uint8_t *bytes=calloc(128,1);assert(bytes);
      p->chunk[0].length=64;p->chunk[0].address=bytes;bytes[pos]=17;
      if(k==1) {bytes[pos+2]=1;bytes[pos+3]=20;}
      if(k==2) {bytes[pos+2]=5;bytes[pos+3]=2;}
      if(k==3) bytes[pos+2]=64;
      NetRxAncillary ancillary;memset(&ancillary,0x5a,sizeof ancillary);
      ancillary.routerAlert=FALSE;NetRxAncillary before;
      memcpy(&before,&ancillary,sizeof before);
      size_t off=pos,next=999;
      error_t e=call(family,p,pos-40,&off,&next,&ancillary);
      if(k==3) assert(e==ERROR_INVALID_OPTION && off==pos && next==999);
      else assert(e==NO_ERROR && off==pos+8 && next==pos);
      if(k==2 && !family) before.routerAlert=TRUE;
      assert(memcmp(&before,&ancillary,sizeof before)==0);
      n++;free(bytes);free(p);
   }
   assert(n==16);puts("ACTIVE outside_candidate=16");
}
static void aliases(void)
{
   for(unsigned family=0;family<2;family++) {
      NetBuffer *p=descriptor(1);uint8_t bytes[128]={0};
      p->chunk[0].length=64;p->chunk[0].address=bytes;size_t off=40;
      assert(call(family,p,0,&off,&off,NULL)==NO_ERROR && off==48);
      free(p);
   }
   puts("ALIASES outside_candidate=2 shared_output_pointer=2");
}
static void helpers(void)
{
   NetBuffer *p=descriptor(0);const size_t empty[]={0,1,SIZE_MAX};unsigned n=0;
   for(unsigned i=0;i<3;i++) { assert(netBufferAt(p,empty[i],SIZE_MAX)==NULL);n++; }
   free(p);p=descriptor(1);uint8_t bytes[4]={0};p->chunk[0].length=4;p->chunk[0].address=bytes;
   const size_t offsets[]={0,1,3,4,SIZE_MAX},lengths[]={0,1,4};
   for(unsigned i=0;i<5;i++) for(unsigned j=0;j<3;j++) {
      void *expected=offsets[i]<4 && lengths[j]<=4-offsets[i] ? bytes+offsets[i] : NULL;
      assert(netBufferAt(p,offsets[i],lengths[j])==expected);n++;
   }
   free(p);assert(n==18);puts("HELPERS direct=18");
}
int main(int argc,char **argv)
{
   assert(argc==2);
   if(!strcmp(argv[1],"early")) early();
   else if(!strcmp(argv[1],"capacity")) capacity();
   else if(!strcmp(argv[1],"active")) active();
   else if(!strcmp(argv[1],"aliases")) aliases();
   else if(!strcmp(argv[1],"helpers")) helpers();
   else if(!strcmp(argv[1],"direct-backend")) icmpv6SendErrorMessage(NULL,0,0,0,NULL,0);
   else if(!strcmp(argv[1],"wrong-position") || !strcmp(argv[1],"option-action")) {
      NetBuffer *p=descriptor(1);uint8_t bytes[64]={0};size_t off=40,next=6;
      p->chunk[0].length=64;p->chunk[0].address=bytes;
      if(!strcmp(argv[1],"option-action")) bytes[42]=128;
      (void)call(0,p,!strcmp(argv[1],"wrong-position")?1:0,&off,&next,NULL);
      abort();
   } else if(!strcmp(argv[1],"false-hop") || !strcmp(argv[1],"false-dest")) {
      NetBuffer *p=descriptor(0);size_t off=SIZE_MAX;
      error_t e=call(!strcmp(argv[1],"false-dest"),p,0,&off,NULL,NULL);
      free(p);assert(e!=ERROR_FAILURE && "FALSE_HEADER_RETURN");
   } else if(!strcmp(argv[1],"false-at")) {
      NetBuffer *p=descriptor(0);void *r=netBufferAt(p,SIZE_MAX,SIZE_MAX);
      free(p);assert(r!=NULL && "FALSE_AT_RETURN");
   } else abort();
   return 0;
}
