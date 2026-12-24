#include "core/net.c"
#include <__fc_builtin.h>

void proofEvaGeneratedEntry(void)
{
   NetContext local, fallback;
   NetInterface localInterface, defaultInterface;
   osMemset(&local, 0, sizeof(local));
   osMemset(&fallback, 0, sizeof(fallback));
   osMemset(&localInterface, 0, sizeof(localInterface));
   osMemset(&defaultInterface, 0, sizeof(defaultInterface));
   local.interfaces = &localInterface;
   fallback.interfaces = &defaultInterface;
   netDefaultContext = Frama_C_interval(0, 1) ? &fallback : NULL;
   netGetDefaultInterface(NULL);
   netGetDefaultInterface(&local);
   netGetDefaultInterface(netDefaultContext);
}
