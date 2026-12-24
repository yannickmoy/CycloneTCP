#include "core/nic.c"
#include <__fc_builtin.h>

void proofEvaGeneratedEntry(void)
{
   NetInterface interface;
   osMemset(&interface, 0, sizeof(interface));
   interface.configured = Frama_C_interval(0, 1);
   interface.nicDriver = Frama_C_interval(0, 1) ? &loopbackDriver : NULL;
   nicTick(&interface);
}
