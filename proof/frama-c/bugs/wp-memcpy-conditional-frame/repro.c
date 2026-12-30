/* SPDX-License-Identifier: Apache-2.0 */
#include <stddef.h>
#include <string.h>
typedef struct { const unsigned char *value; size_t length; } View;

/*@ requires \valid(v);
    requires n > 0;
    requires valid_read_or_empty((char *)src, n);
#ifdef DIRECT_FRAME
    assigns *v;
#else
    assigns v[0 .. (src != \null ? 0 : -1)];
#endif
    ensures v->value == src && v->length == n;
*/
void init_view(View *v, const unsigned char *src, size_t n)
{ v->value = src; v->length = n; }

/*@ requires n > 0;
    requires valid_or_empty(dst, n);
    requires valid_read_or_empty((char *)src, n);
    requires \separated(dst+(0 .. n-1), src+(0 .. n-1));
    assigns dst[0 .. n-1];
*/
void reproduce(char *dst, const unsigned char *src, size_t n)
{
    View v;
    init_view(&v, src, n);
    memcpy(dst, v.value, v.length);
#ifdef NEGATIVE_CONTROL
    /*@ assert copied: memcmp{Here,Here}(dst, (char *)v.value, v.length) != 0; */
#else
    /*@ assert copied: memcmp{Here,Here}(dst, (char *)v.value, v.length) == 0; */
#endif
}
