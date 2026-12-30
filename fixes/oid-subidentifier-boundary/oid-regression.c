#include "core/net.h"
#include "mibs/mib_common.h"
#include "encoding/oid.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>

static unsigned long cases;

static void check(uint32_t value, size_t start, size_t capacity)
{
   uint8_t bytes[32], expected[32], reversed[5];
   uint32_t remaining = value;
   size_t width = 0;
   do { reversed[width++] = remaining % 128; remaining /= 128; } while(remaining);
   for(unsigned target = 0; target < 4; target++)
   {
      uint32_t actual = target == 3 ? (uint16_t)value : value;
      if(actual != value) continue;
      memset(bytes, 0xA5, sizeof(bytes));
      memcpy(expected, bytes, sizeof(bytes));
      size_t position = start;
      int fits = start <= capacity && width <= capacity - start;
      if(fits)
      {
         assert(start + width <= sizeof(bytes));
         for(size_t k = 0; k < width; k++)
            expected[start+k] = reversed[width-1-k] + (k+1<width ? 128 : 0);
      }
      error_t err;
      if(target == 0) err = oidEncodeSubIdentifier(bytes, capacity, &position, value);
      else if(target == 1) err = mibEncodeIndex(bytes, capacity, &position, value);
      else if(target == 2) err = mibEncodeUnsigned32(bytes, capacity, &position, value);
      else err = mibEncodePort(bytes, capacity, &position, (uint16_t)value);
      assert(err == (fits ? NO_ERROR : ERROR_BUFFER_OVERFLOW));
      assert(position == (fits ? start + width : start));
      assert(memcmp(bytes, expected, sizeof(bytes)) == 0);
      cases++;
   }
}

int main(void)
{
   for(uint32_t v = 0; v <= 65535; v++)
      for(size_t start = 0; start < 3; start++)
         for(size_t capacity = start; capacity <= start+5; capacity++)
            check(v, start, capacity);
   const uint32_t values[] = {127,128,16383,16384,2097151,2097152,268435455,268435456,UINT32_MAX};
   for(size_t v = 0; v < sizeof(values)/sizeof(values[0]); v++)
   {
      for(size_t cap = 0; cap <= 8; cap++) check(values[v], 2, cap);
      for(size_t delta = 0; delta < 5; delta++)
      {
         check(values[v], SIZE_MAX-delta, 8);
         if(delta == 0) check(values[v], SIZE_MAX, SIZE_MAX);
      }
   }
   size_t pos = SIZE_MAX;
   assert(oidEncodeSubIdentifier(NULL, 0, &pos, 0) == ERROR_BUFFER_OVERFLOW);
   assert(pos == SIZE_MAX);
   printf("OID regression cases=%lu plus NULL rejected-output control\n", cases);
   return 0;
}
