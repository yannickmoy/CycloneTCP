#include "ipv6/ipv6.c"
#include <__fc_builtin.h>

void proofEvaGeneratedEntry(void)
{
   char input[48];
   Ipv6Addr output;
   Frama_C_make_unknown(input, sizeof(input));
   input[47] = '\0';
   ipv6StringToAddr(input, &output);
}
