#include "core/net.h"
#include <assert.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static NetBuffer *descriptor(unsigned count) {
 NetBuffer *b=malloc(sizeof(NetBuffer)+count*sizeof(ChunkDesc));
 assert(b!=NULL); b->chunkCount=count; return b;
}
static void encoded(unsigned family,uint8_t next,size_t frag,uint32_t id,uint8_t expected[8]) {
 expected[0]=next; expected[1]=0;
 if(family==0) { expected[2]=5;expected[3]=2;expected[4]=0;expected[5]=0;expected[6]=1;expected[7]=0; }
 else { expected[2]=(uint8_t)(frag>>8);expected[3]=(uint8_t)frag;expected[4]=(uint8_t)(id>>24);expected[5]=(uint8_t)(id>>16);expected[6]=(uint8_t)(id>>8);expected[7]=(uint8_t)id; }
}
static error_t invoke(unsigned family,uint8_t *next,NetBuffer *b,size_t *offset,size_t frag,uint32_t id) {
 return family==0 ? ipv6FormatHopByHopOptHeader(next,b,offset) : ipv6FormatFragmentHeader(id,frag,next,b,offset);
}
static void early(void) {
 static const size_t offsets[8]={0,1,2,3,4,5,6,7};unsigned calls=0;
 for(unsigned f=0;f<2;f++) for(unsigned i=0;i<8;i++) {
  assert(invoke(f,NULL,NULL,(size_t *)&offsets[i],SIZE_MAX,UINT32_MAX)==ERROR_INVALID_PARAMETER);
  assert(offsets[i]==i);calls++;
 }
 assert(calls==16);puts("EARLY target=16");
}
static void one(unsigned family,size_t initial,uint8_t previous,size_t frag,uint32_t id) {
 NetBuffer *b=descriptor(1);uint8_t *data=malloc(64);assert(data!=NULL);memset(data,0xa5,64);
 b->chunk[0].address=data;b->chunk[0].length=64;
 size_t offset=initial;uint8_t next=previous,expected[64];memset(expected,0xa5,sizeof(expected));
 encoded(family,previous,frag,id,expected+initial-8);
 assert(invoke(family,&next,b,&offset,frag,id)==NO_ERROR);
 assert(offset==initial-8 && next==(family==0?0:44));assert(memcmp(data,expected,64)==0);
 assert(b->chunkCount==1 && b->chunk[0].address==data && b->chunk[0].length==64);
 free(data);free(b);
}
static void matrix(void) {
 const size_t offsets[]={8,9,16,24,32},frags[]={0,0x9abc,SIZE_MAX};
 const uint8_t nexts[]={0,17,255};const uint32_t ids[]={0,0x12345678,UINT32_MAX};unsigned calls=0;
 for(size_t o=0;o<5;o++) for(size_t n=0;n<3;n++) {one(0,offsets[o],nexts[n],0,0);calls++;
  for(size_t f=0;f<3;f++) for(size_t i=0;i<3;i++){one(1,offsets[o],nexts[n],frags[f],ids[i]);calls++;}
 }
 assert(calls==150);puts("MATRIX target=150");
}
static void partial(void) {
 for(unsigned f=0;f<2;f++) {
  NetBuffer *b=descriptor(1);uint8_t *data=malloc(64);assert(data!=NULL);
  b->chunkCount=UINT_MAX;b->chunk[0].address=data;b->chunk[0].length=64;
  size_t offset=16;uint8_t next=17,expected[8];encoded(f,17,0x9abc,0x12345678,expected);
  assert(invoke(f,&next,b,&offset,0x9abc,0x12345678)==NO_ERROR);
  assert(offset==8 && next==(f==0?0:44));assert(memcmp(data+8,expected,8)==0);
  assert(b->chunkCount==UINT_MAX);free(data);free(b);
 }
 puts("PARTIAL target=2 first_only_count=UINT_MAX unwritten_payload=1");
}
static void broader(void) {
 unsigned calls=0;
 for(unsigned f=0;f<2;f++) {
  for(unsigned first=0;first<=8;first+=4) {
   NetBuffer *b=descriptor(2);uint8_t *one=malloc(16),*two=malloc(32);assert(one && two);memset(one,0xa5,16);memset(two,0xa5,32);
   b->chunk[0].address=one;b->chunk[0].length=(uint16_t)first;b->chunk[1].address=two;b->chunk[1].length=32;
   size_t offset=first+8;uint8_t next=17,expected[32];memset(expected,0xa5,32);encoded(f,17,0x9abc,0x12345678,expected);
   assert(invoke(f,&next,b,&offset,0x9abc,0x12345678)==NO_ERROR);assert(offset==first && next==(f==0?0:44));assert(memcmp(two,expected,32)==0);
   for(unsigned k=0;k<16;k++) { assert(one[k]==0xa5); }
   free(one);free(two);free(b);calls++;
  }
  NetBuffer *b=descriptor(1);uint8_t *data=malloc(64);assert(data);b->chunk[0].address=data;b->chunk[0].length=64;
  size_t offset=8;uint8_t expected[64];memset(data,0xa5,64);memset(expected,0xa5,64);encoded(f,0,0x9abc,0x12345678,expected);
  assert(invoke(f,(uint8_t *)&offset,b,&offset,0x9abc,0x12345678)==NO_ERROR);assert(offset==(f==0?0:44));assert(memcmp(data,expected,64)==0);calls++;
  offset=8;memset(data,0xa5,64);memset(expected,0xa5,64);encoded(f,0xa5,0x9abc,0x12345678,expected);expected[5]=(f==0?0:44);
  assert(invoke(f,data+5,b,&offset,0x9abc,0x12345678)==NO_ERROR);assert(offset==0);assert(memcmp(data,expected,64)==0);calls++;
  offset=8;uint8_t next=17;b->chunk[0].length=4;memset(data,0xa5,64);memset(expected,0xa5,64);encoded(f,17,0x9abc,0x12345678,expected);
  assert(invoke(f,&next,b,&offset,0x9abc,0x12345678)==NO_ERROR);assert(offset==0);assert(memcmp(data,expected,64)==0);calls++;
  free(data);free(b);
 }
 assert(calls==12);puts("BROADER target=12 later_chunk=6 alias_offset=2 alias_payload=2 logical_short=2");
}
static void helpers(void) {
 NetBuffer *empty=descriptor(0);assert(netBufferAt(empty,SIZE_MAX,SIZE_MAX)==NULL);free(empty);unsigned calls=1;
 NetBuffer *b=descriptor(1);uint8_t *data=malloc(16);assert(data);b->chunk[0].address=data;b->chunk[0].length=16;
 const size_t lengths[]={0,1,16,17};
 for(size_t offset=0;offset<=16;offset++) for(unsigned i=0;i<4;i++) {
  void *expected=(offset<16 && lengths[i]<=16-offset) ? data+offset : NULL;
  assert(netBufferAt(b,offset,lengths[i])==expected);calls++;
 }
 free(data);free(b);assert(calls==69);puts("HELPERS direct=69");
}
int main(int argc,char **argv) {
 assert(argc==2);assert(sizeof(Ipv6HopByHopOptHeader)+sizeof(Ipv6RouterAlertOption)+sizeof(Ipv6Option)==8 && sizeof(Ipv6FragmentHeader)==8);
 const uint16_t endian=1;assert(((const uint8_t *)&endian)[0]==1);
 if(strcmp(argv[1],"early")==0)early();else if(strcmp(argv[1],"matrix")==0)matrix();else if(strcmp(argv[1],"partial")==0)partial();else if(strcmp(argv[1],"broader")==0)broader();else if(strcmp(argv[1],"helpers")==0)helpers();
 else if(strcmp(argv[1],"false-hop")==0){const size_t off=7;(void)ipv6FormatHopByHopOptHeader(NULL,NULL,(size_t *)&off);assert(!"FALSE_HOP");}
 else if(strcmp(argv[1],"false-fragment")==0){const size_t off=0;(void)ipv6FormatFragmentHeader(0,0,NULL,NULL,(size_t *)&off);assert(!"FALSE_FRAGMENT");}
 else if(strcmp(argv[1],"false-at")==0){NetBuffer *b=descriptor(1);uint8_t *data=malloc(16);assert(data);b->chunk[0].address=data;b->chunk[0].length=16;void *p=netBufferAt(b,0,0);assert(p==NULL && "FALSE_AT");}
 else assert(!"UNKNOWN_MODE");
 return 0;
}
