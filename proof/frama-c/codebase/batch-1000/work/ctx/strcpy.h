/* Body for strcpy so that Eva keeps the terminator. */
char *strcpy(char *d, const char *s)
{
   size_t i = 0;
   //@ loop unroll 80;
   while(s[i] != 0) { d[i] = s[i]; i++; }
   d[i] = 0; return d;
}
