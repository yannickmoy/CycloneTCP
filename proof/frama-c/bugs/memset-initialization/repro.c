/* SPDX-License-Identifier: Apache-2.0 */
#include <string.h>
#ifdef EXTEND_MEMSET
/*@ ensures initialized_bytes: \initialized((char *)s + (0 .. n-1)); */
extern void *memset(void *s, int c, size_t n);
#endif
/*@ requires valid_or_empty(p,n);
    assigns p[0..n-1];
    ensures \initialized(p+(0..n-1));
*/
void library_clear(char *p, size_t n) { memset(p,0,n); }
/*@ requires \valid(p+(0..n-1));
    assigns p[0..n-1];
    ensures \initialized(p+(0..n-1));
*/
void loop_clear(char *p, size_t n) {
  size_t i=0;
  /*@ loop invariant 0 <= i <= n;
      loop invariant \initialized(p+(0..i-1));
      loop assigns i,p[0..n-1];
      loop variant n-i;
  */
#ifdef BROKEN_LOOP
  while(i<n/2) { p[i]=0; ++i; }
#else
  while(i<n) { p[i]=0; ++i; }
#endif
}
