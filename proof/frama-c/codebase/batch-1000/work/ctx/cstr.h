#include "@WORK@/ctx/printf.h"
#include "@WORK@/ctx/strlen.h"
/* Comparison results are left free (more behaviours than C allows); the strings are read up to the terminator. */
int evaStrcmp(const char *a, const char *b) { evaStrlen(a); evaStrlen(b); return Frama_C_interval(-1, 1); }
int evaStrncmp(const char *a, const char *b, size_t n) { size_t i = 0; //@ loop unroll 16;
   while(i < n && a[i] != 0 && b[i] != 0) i++; return Frama_C_interval(-1, 1); }
char *evaStrchr(const char *s, int c) { size_t i = 0; //@ loop unroll 1600;
   while(s[i] != 0) { if(s[i] == (char) c) return (char *) s + i; i++; } return c == 0 ? (char *) s + i : NULL; }
char *evaStrrchr(const char *s, int c) { size_t i = 0; char *r = NULL; //@ loop unroll 1600;
   while(s[i] != 0) { if(s[i] == (char) c) r = (char *) s + i; i++; } return r; }
char *evaStrcpy(char *d, const char *s) { size_t i = 0; //@ loop unroll 1600;
   while(s[i] != 0) { d[i] = s[i]; i++; } d[i] = 0; return d; }
char *evaStrcat(char *d, const char *s) { evaStrcpy(d + evaStrlen(d), s); return d; }
char *evaStrncpy(char *d, const char *s, size_t n) { size_t i = 0, j; //@ loop unroll 1600;
   while(i < n && s[i] != 0) { d[i] = s[i]; i++; } //@ loop unroll 1600;
   for(j = i; j < n; j++) d[j] = 0; return d; }
static int evaIn(char c, const char *delim) { int i = 0; //@ loop unroll 5;
   while(delim[i] != 0) { if(delim[i] == c) return 1; i++; } return 0; }
char *evaStrtok(char *s, const char *delim, char **last) { char *r; if(s == NULL) s = *last; if(s == NULL) return NULL; //@ loop unroll 1600;
   while(*s != 0 && evaIn(*s, delim)) s++; if(*s == 0) { *last = s; return NULL; } r = s; //@ loop unroll 1600;
   while(*s != 0 && !evaIn(*s, delim)) s++; if(*s != 0) { *s = 0; *last = s + 1; } else *last = s; return r; }
