#include "core/net.h"
#include "mld/mld_debug.h"
#include <stdio.h>
int main(void)
{
   MldListenerQueryV2 query = {0};
   const uint16_t response[] = {0, 1, 0x1234, 0x8001, 0xffff};
   const uint8_t qqic[] = {0, 1, 127, 128, 255};
   size_t i, j;
   for(i = 0; i < sizeof(response) / sizeof(response[0]); i++)
   {
      for(j = 0; j < sizeof(qqic) / sizeof(qqic[0]); j++)
      {
         query.maxRespCode = htons(response[i]);
         query.qqic = qqic[j];
         printf("CHECK %u %u\n",response[i],qqic[j]);
         mldDumpQueryV2(&query, sizeof(query));
      }
   }
   return 0;
}
