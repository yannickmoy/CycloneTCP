#include "proof/frama-c/models/spi_callbacks.h"
#include <__fc_builtin.h>
/* Eva-only abstraction: hardware-token values are never observed by the
 * selected callers; transfer results range over every byte. Entropy is
 * analysis bookkeeping. These are not verified platform implementations.
 */
void proofSpiAssertCs(void) {}
void proofSpiDeassertCs(void) {}
uint8_t proofSpiTransfer(uint8_t data)
{
   return Frama_C_interval(0, 255);
}
