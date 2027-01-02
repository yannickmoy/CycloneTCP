/* C string functions used by the file, with their C11/POSIX behaviour: defined in ctx/cstr.h and used for Eva only, so that each access is checked where it happens. */
#ifndef PROOF_WP
#include <stddef.h>
#define osStrlen evaStrlen
#define osStrcmp evaStrcmp
#define osStrcasecmp evaStrcmp
#define osStrncasecmp evaStrncmp
#define osStrchr evaStrchr
#define osStrcpy(d, s) (void) evaStrcpy(d, s)
#define osStrncpy(d, s, n) (void) evaStrncpy(d, s, n)
#define osStrcat(d, s) (void) evaStrcat(d, s)
#define osStrtok_r evaStrtok
#define strrchr evaStrrchr
#define osSprintf evaSprintf
size_t evaStrlen(const char *s); int evaStrcmp(const char *a, const char *b); int evaStrncmp(const char *a, const char *b, size_t n); char *evaStrchr(const char *s, int c); char *evaStrrchr(const char *s, int c);
char *evaStrcpy(char *d, const char *s); char *evaStrncpy(char *d, const char *s, size_t n); char *evaStrcat(char *d, const char *s); char *evaStrtok(char *s, const char *delim, char **last); int evaSprintf(char *dest, const char *format, ...);
#endif
