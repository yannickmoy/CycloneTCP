/* SPDX-License-Identifier: Apache-2.0 */
#include <stddef.h>
#include <string.h>
typedef struct { size_t length; const unsigned char *value; } View;

/*@ requires \valid(v);
    requires valid_read_or_empty((char *)src, length);
    requires \separated(v, src+(0 .. length-1));
#ifdef DIRECT_FRAME
    assigns *v;
#else
    assigns v[0 .. (length > 0 ? 0 : -1)];
#endif
    ensures \result == 0 ==> length >= 2 && v->value == src+2 && v->length == src[1] && v->length <= length-2;
*/
int parse_view(View *v, const unsigned char *src, size_t length)
{
    if(length < 2) return 1;
    if(src[1] > length-2) return 1;
    v->length = src[1]; v->value = src+2;
    return 0;
}

/*@ requires \valid(dst+(0 .. 31));
    requires valid_read_or_empty((char *)src, length);
    requires \separated(dst+(0 .. 31), src+(0 .. length-1));
    assigns dst[0 .. 31];
*/
void reproduce(char *dst, const unsigned char *src, size_t length)
{
    View v;
    int error = parse_view(&v, src, length);
    if(error) return;
    if(v.length > 32) return;
    memcpy(dst, v.value, v.length);
    /*@ assert copied: memcmp{Here,Here}(dst, (char *)v.value, v.length) == 0; */
}
