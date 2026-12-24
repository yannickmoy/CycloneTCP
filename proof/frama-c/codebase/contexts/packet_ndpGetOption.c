#include "ipv6/ndp_misc.c"
#include <__fc_builtin.h>

void proofEvaGeneratedEntry(void)
{
   uint8_t options[512];
   Frama_C_make_unknown((char *)options, sizeof(options));
   ndpGetOption(options, Frama_C_interval(0, sizeof(options)),
      Frama_C_interval(0, 255));
}
