/* WP runs only. WP 33 gives every string literal the content 0, so comparing one buffer with two literals becomes contradictory.
   This memcmp keeps the real one's requirements and says nothing about its result. */
#include <string.h>
/*@ requires valid_read_or_empty(a, n) && valid_read_or_empty(b, n); requires \initialized((char *)a + (0 .. n-1)) && \initialized((char *)b + (0 .. n-1));
    terminates \true; exits \false; assigns \result \from indirect:((char *)a)[0 .. n-1], indirect:((char *)b)[0 .. n-1]; */
int opaqueMemcmp(const void *a, const void *b, size_t n);
#undef memcmp
#define memcmp(a, b, n) opaqueMemcmp(a, b, n)
