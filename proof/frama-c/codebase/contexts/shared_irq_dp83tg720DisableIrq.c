#include "drivers/phy/dp83tg720_driver.c"
#include <__fc_builtin.h>
static const ExtIntDriver proofDriver = {.enableIrq = proofExtIntEnableIrq, .disableIrq = proofExtIntDisableIrq};
void proofEvaGeneratedEntry(void)
{
   NetInterface interface;
   osMemset(&interface, 0, sizeof(interface));
   interface.extIntDriver = Frama_C_interval(0, 1) ? &proofDriver : NULL;
   dp83tg720DisableIrq(&interface);
}
