/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Diagnostic entry contexts only; see EVA_WP_PREFIX.md for coverage limits. */
#include "core/net.h"
#include "ipv6/ipv6_misc.h"

/*@ requires \valid_read(a) && \valid_read(b);
    requires \initialized(a->b + (0 .. 15)) &&
             \initialized(b->b + (0 .. 15));
    assigns \nothing;
*/
bool_t evaPrefixEntry(const Ipv6Addr *a, const Ipv6Addr *b, size_t n)
{
   return ipv6CompPrefix(a, b, n);
}

/* Negative control for the library model, not a production C defect claim. */
void evaPrefixEscaped(void)
{
   union { Ipv6Addr addr; void *pointer; } u;
   Ipv6Addr other;
   unsigned int i;

   for(i = 0; i < 16; i++)
   {
      u.addr.b[i] = 0;
      other.b[i] = 0;
   }
   {
      int local;
      u.pointer = &local;
   }
   (void) ipv6CompPrefix(&u.addr, &other, 16);
}
