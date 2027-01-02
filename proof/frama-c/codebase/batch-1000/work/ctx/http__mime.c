#include <__fc_builtin.h>
#include "http/mime.h"
/* Lengths 0 to 7 one by one, then every length from 8 to 299 together: extensions have at most 6 characters, so longer names behave alike. */
void eva_main(void)
{
   static char_t name[300]; int n, k;
   //@ loop unroll 9;
   for(n = 0; n <= 8; n++)
   {
      Frama_C_make_unknown(name, sizeof(name)); name[299] = 0;
      //@ loop unroll 8;
      for(k = 0; k < n; k++) name[k] = Frama_C_interval(0, 1) ? Frama_C_interval(1, 127) : Frama_C_interval(-128, -1);
      if(n < 8) name[n] = 0;
      mimeGetType(name);
   }
   mimeGetType(NULL);
}
