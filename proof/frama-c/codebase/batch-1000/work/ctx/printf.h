/* Body for the sprintf conversions used in the batch (%s, %u, %d, %zu, %x with 0 and width): writes exactly what C requires and returns the length. */
#include <stdarg.h>
#include <string.h>
#include <__fc_builtin.h>
static int evaDigits(char *d, unsigned long v, unsigned base, int width) { int n = 1, i; unsigned long k = v; //@ loop unroll 24;
   while(k >= base) { k /= base; n++; } if(n < width) n = width; //@ loop unroll 24;
   for(i = 0; i < n; i++) d[i] = Frama_C_interval(48, 102); return n; }
int evaSprintf(char *dest, const char *f, ...)
{
   va_list a; size_t n = 0, k; int w, l; va_start(a, f);
   //@ loop unroll 120;
   while(*f != 0)
   {
      if(*f != '%') { dest[n++] = *f++; continue; }
      f++; w = 0; l = 0; //@ loop unroll 4;
      while(*f >= '0' && *f <= '9') w = w * 10 + *f++ - '0';
      if(*f == 'z' || *f == 'l') { l = 1; f++; } //@ loop unroll 3;
      while(*f == 'h') f++;
      if(*f == 's') { const char *s = va_arg(a, const char *); k = strlen(s); if(k > 0) memcpy(dest + n, s, k); n += k; }
      else if(*f == 'u' || *f == 'd') n += evaDigits(dest + n, l ? va_arg(a, unsigned long) : va_arg(a, unsigned int), 10, w);
      else if(*f == 'x' || *f == 'X') n += evaDigits(dest + n, l ? va_arg(a, unsigned long) : va_arg(a, unsigned int), 16, w);
      else { //@ assert unsupported_conversion: \false;
         ; }
      f++;
   }
   dest[n] = 0; va_end(a); return n;
}
