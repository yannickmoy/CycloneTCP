#include "core/net.h"
#include "core/net_mem.h"
#include "ipv6/ipv6.h"
#include <stdlib.h>

/*@ terminates \true; exits \false; assigns \nothing; */
void hopEmpty(void)
{
   const NetBuffer packet = {.chunkCount = 0};
   const size_t offset = SIZE_MAX;
   error_t e = ipv6ParseHopByHopOptHeader(NULL, &packet, SIZE_MAX,
      (size_t *)&offset, NULL, NULL);
   /*@ assert returned: e == ERROR_FAILURE; */
   /*@ assert unchanged: offset == SIZE_MAX; */
}

/*@ terminates \true; exits \false; assigns \nothing; */
void destEmpty(void)
{
   const NetBuffer packet = {.chunkCount = 0};
   const size_t offset = SIZE_MAX;
   error_t e = ipv6ParseDestOptHeader(NULL, &packet, 0,
      (size_t *)&offset, NULL);
   /*@ assert returned: e == ERROR_FAILURE; */
   /*@ assert unchanged: offset == SIZE_MAX; */
}

/*@ terminates \true; exits \false; */
void secondFailure(void)
{
   NetBuffer *packet = malloc(sizeof(NetBuffer) + sizeof(ChunkDesc));
   Ipv6HopByHopOptHeader *header = malloc(sizeof(Ipv6HopByHopOptHeader));
   const size_t offset = 0;
   if(packet == NULL || header == NULL) { free(packet); free(header); return; }
   packet->chunkCount = 1;
   packet->chunk[0].length = sizeof(Ipv6HopByHopOptHeader);
   packet->chunk[0].address = header;
   header->hdrExtLen = 0;
   error_t h = ipv6ParseHopByHopOptHeader(NULL, packet, SIZE_MAX,
      (size_t *)&offset, NULL, NULL);
   error_t d = ipv6ParseDestOptHeader(NULL, packet, SIZE_MAX,
      (size_t *)&offset, NULL);
   /*@ assert hop_returned: h == ERROR_FAILURE; */
   /*@ assert dest_returned: d == ERROR_FAILURE; */
   /*@ assert unchanged: offset == 0; */
   free(header);
   free(packet);
}

/*@ terminates \true; exits \false; assigns \nothing; */
void atEmpty(void)
{
   const NetBuffer packet = {.chunkCount = 0};
   void *p = netBufferAt(&packet, SIZE_MAX, SIZE_MAX);
   /*@ assert returned: p == \null; */
}

/*@ ensures false_control: \false; */
void falseHop(void) { hopEmpty(); }
/*@ ensures false_control: \false; */
void falseDest(void) { destEmpty(); }
/*@ ensures false_control: \false; */
void falseAt(void) { atEmpty(); }

void negativeOffset(void)
{ const NetBuffer p = {.chunkCount = 0}; ipv6ParseHopByHopOptHeader(NULL, &p, 0, NULL, NULL, NULL); }
void negativeOffsetInit(void)
{ const NetBuffer p = {.chunkCount = 0}; size_t x; ipv6ParseDestOptHeader(NULL, &p, 0, &x, NULL); }
void negativeCount(void)
{ size_t x=0; ipv6ParseHopByHopOptHeader(NULL, NULL, 0, &x, NULL, NULL); }
void negativeCountInit(void)
{ NetBuffer p; size_t x=0; ipv6ParseDestOptHeader(NULL, &p, 0, &x, NULL); }
void negativeSingle(void)
{ const NetBuffer p = {.chunkCount = 2}; size_t x=0; ipv6ParseHopByHopOptHeader(NULL, &p, 0, &x, NULL, NULL); }
void negativeReachedLength(void)
{
   NetBuffer *p=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc));
   Ipv6HopByHopOptHeader *h=malloc(sizeof(Ipv6HopByHopOptHeader));
   size_t x=0;
   if(p==NULL || h==NULL) { free(p);free(h);return; }
   p->chunkCount=1;p->chunk[0].length=2;p->chunk[0].address=h;
   ipv6ParseHopByHopOptHeader(NULL,p,0,&x,NULL,NULL);
   free(h);free(p);
}
void ordinaryActiveChallenge(void)
{
   NetBuffer *p=malloc(sizeof(NetBuffer)+sizeof(ChunkDesc));
   uint8_t *bytes=calloc(8,1);size_t x=0,n=0;
   if(p==NULL || bytes==NULL) { free(p);free(bytes);return; }
   p->chunkCount=1;p->chunk[0].length=8;p->chunk[0].address=bytes;
   ipv6ParseDestOptHeader(NULL,p,0,&x,&n);
   free(bytes);free(p);
}
