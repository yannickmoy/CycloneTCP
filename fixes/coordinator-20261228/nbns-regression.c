#include "core/net.h"
#include "netbios/nbns_common.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(void)
{
   union { NbnsHeader align; uint8_t data[128]; } message;
   unsigned calls = 0; char name[16];
   memset(&message, 0, sizeof(message));
   message.data[12] = 32;
   for(unsigned i = 13; i < 45; i++) message.data[i] = 'A';
   for(unsigned i = 13; i < 43; i += 2) message.data[i] = 'C';
   assert(nbnsParseName(&message.align, 47, 12, name) == 46);
   assert(name[0] == 0);
   assert(nbnsCompareName(&message.align, 47, 12, "") == TRUE); calls += 2;
   for(unsigned k = 0; k < 64; k++)
   {
      memset(name, 0x5A, sizeof(name));
      assert(nbnsParseName(&message.align, 64, SIZE_MAX-k, name) == 0);
      assert(name[0] == 0x5A);
      assert(nbnsCompareName(&message.align, 64, SIZE_MAX-k, "") == FALSE);
      calls += 2;
   }
   for(size_t n = 0; n <= 34; n++)
   {
      assert(nbnsParseName(NULL, n, 0, NULL) == 0);
      assert(nbnsCompareName(NULL, n, 0, NULL) == FALSE); calls += 2;
   }
   printf("NBNS bounds regression calls=%u\n", calls);
}
