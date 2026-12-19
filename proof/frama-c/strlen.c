/* SPDX-License-Identifier: LGPL-2.1 */
/* From Frama-C 33.0 libc/string.c, CEA (Commissariat a l'energie atomique
 * et aux energies alternatives). The loop annotations are added here.
 * This standard-C model is inlined during proof, never linked into CycloneTCP.
 */
#include <string.h>
#include <stdint.h>
/*@ requires length_bound: strlen(s) < SIZE_MAX;
    requires initialized: \initialized(s + (0 .. strlen(s)));
*/
size_t strlen(const char *s)
{
  size_t i;
  /*@ loop invariant bounds: 0 <= i <= strlen(s);
      loop invariant initialized: \initialized(&i);
      loop assigns i;
      loop variant strlen(s) - i;
  */
  for (i = 0; s[i] != 0; i++);
  return i;
}
