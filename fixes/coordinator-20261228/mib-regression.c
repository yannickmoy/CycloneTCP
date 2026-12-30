#include "mibs/mib_common.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(void)
{
   unsigned calls = 0;
   for(unsigned value = 0; value < 256; value++)
   for(unsigned implied = 0; implied < 2; implied++)
   {
      uint8_t input[1] = {value}, encoded[16], decoded[4];
      memset(encoded, 0xA5, sizeof(encoded)); memset(decoded, 0xA5, sizeof(decoded));
      size_t pos = 0, len = 99;
      assert(mibEncodeObjectIdentifier(encoded, sizeof(encoded), &pos,
         input, 1, implied) == NO_ERROR);
      size_t readPos = 0;
      assert(mibDecodeObjectIdentifier(encoded, pos, &readPos, decoded,
         sizeof(decoded), &len, implied) == NO_ERROR);
      assert(readPos == pos && len == 1 && decoded[0] == value);
      assert(decoded[1] == 0xA5); calls += 2;
   }
   uint8_t encoded[] = {2, 1, 8}, output[2] = {0xA5, 0xA5};
   size_t pos = 0, len = 99;
   assert(mibDecodeObjectIdentifier(encoded, sizeof(encoded), &pos,
      output, 0, &len, FALSE) == ERROR_BUFFER_OVERFLOW);
   assert(output[0] == 0xA5 && len == 0); calls++;
   printf("MIB round-trip regression calls=%u\n", calls);
}
