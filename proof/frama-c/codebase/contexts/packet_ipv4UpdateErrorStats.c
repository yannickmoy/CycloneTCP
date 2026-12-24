#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <limits.h>

void proofEvaGeneratedEntry(void)
{
   NetInterface interface = {0};
   NetContext context = {0};
   interface.netContext = &context;
   Frama_C_make_unknown((char *)&interface.ipv4IfStats,
      sizeof(interface.ipv4IfStats));
   Frama_C_make_unknown((char *)&context.ipv4SystemStats,
      sizeof(context.ipv4SystemStats));
   ipv4UpdateErrorStats(&interface, Frama_C_interval(INT_MIN, INT_MAX));
}
