#include "http/http_common.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(void)
{
   unsigned char input[4096], inplace[8193];
   char output[8193]; unsigned long calls = 0;
   const char digits[] = "0123456789abcdef";
   for(size_t n = 0; n <= sizeof(input); n++)
   {
      for(size_t k = 0; k < n; k++) input[k] = (unsigned char)(k + n);
      memcpy(inplace, input, n);
      httpEncodeHexString(input, n, output);
      httpEncodeHexString(inplace, n, (char *)inplace);
      assert(output[2*n] == 0 && inplace[2*n] == 0);
      for(size_t k = 0; k < n; k++)
      {
         assert(output[2*k] == digits[input[k]/16]);
         assert(output[2*k+1] == digits[input[k]%16]);
      }
      assert(memcmp(inplace, output, 2*n+1) == 0); calls += 2;
   }
   printf("HTTP hex regression calls=%lu; no huge-buffer runtime claim\n", calls);
}
