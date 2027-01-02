/* Termination runs only: the C library functions return (its ACSL contracts do not say so, and WP then makes their callers' goals false). */
#include <string.h>
#include <ctype.h>
#include <stdlib.h>
#include <inttypes.h>
#include <strings.h>
#define ANY terminates \true; exits \false
/*@ ANY; assigns ((char *)d)[0 .. n-1], \result; */ void *tMemcpy(void *d, const void *s, size_t n);
/*@ ANY; assigns ((char *)d)[0 .. n-1], \result; */ void *tMemset(void *d, int c, size_t n);
/*@ ANY; assigns \result; */ int tMemcmp(const void *a, const void *b, size_t n);
/*@ ANY; assigns \result; */ int tStrcmp(const char *a, const char *b);
/*@ ANY; assigns \result; */ size_t tStrlen(const char *a);
/*@ ANY; assigns d[0 ..], \result; */ char *tStrcpy(char *d, const char *s);
/*@ ANY; assigns \result; */ int tChar(int c);
/*@ logic integer tStrlen(char *s) = strlen(s); logic integer tMemcmp{L1,L2}(char *a, char *b, integer n) = memcmp{L1,L2}(a, b, n);
    logic integer tStrcmp(char *a, char *b) = strcmp(a, b); */
#undef ANY
#undef memcpy
#undef memmove
#undef memset
#undef memcmp
#undef strcmp
#undef strlen
#undef strcpy
#undef toupper
#undef tolower
#define memcpy tMemcpy
#define memmove tMemcpy
#define memset tMemset
#define memcmp tMemcmp
#define strcmp tStrcmp
#define strlen tStrlen
#define strcpy tStrcpy
#define toupper tChar
#define tolower tChar
