/* Body for strcmp so that Eva follows comparisons of known names. */
int strcmp(const char *a, const char *b)
{
   size_t i = 0;
   //@ loop unroll 64;
   while(a[i] != 0 && a[i] == b[i]) i++;
   return (unsigned char) a[i] - (unsigned char) b[i];
}
