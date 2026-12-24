#include "core/ethernet.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
 char input[40]; Eui64 output;
 Frama_C_make_unknown(input, sizeof(input));
 input[39] = 0;
 eui64StringToAddr(input, &output);
}
