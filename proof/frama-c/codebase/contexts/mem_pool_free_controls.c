#include "core/net_mem.c"
#include <stdlib.h>
void positive(void) {
   void *p=malloc(32);
   memPoolFree(p);
   memPoolFree(NULL);
   p=malloc(0);
   memPoolFree(p);
}
void negative_stack(void) {
   unsigned char bytes[8];
   memPoolFree(bytes);
}
void negative_interior(void) {
   unsigned char *p=malloc(8);
   if(p != NULL) memPoolFree(p+1);
}
