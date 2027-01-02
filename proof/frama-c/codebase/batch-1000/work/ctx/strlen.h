/* strlen by reading the string: the accesses are checked instead of the string precondition of the libc contract. */
size_t evaStrlen(const char *s)
{
   size_t i = 0;
   //@ loop unroll 1600;
   while(s[i] != 0) i++;
   return i;
}
