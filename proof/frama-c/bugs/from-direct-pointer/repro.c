/* SPDX-License-Identifier: Apache-2.0 */
#include <__fc_builtin.h>

#ifdef OMIT_OFFSET_DEPENDENCY
/*@ requires \valid_read(data + (0 .. 255));
    requires \initialized(data);
    assigns \result \from data, indirect:data, indirect:data[0];
    ensures \valid_read(\result);
*/
#elif defined(EXPLICIT_INDIRECT)
/*@ requires \valid_read(data + (0 .. 255));
    requires \initialized(data);
    assigns \result \from data, data[0], indirect:data;
    ensures \valid_read(\result);
*/
#else
/*@ requires \valid_read(data + (0 .. 255));
    requires \initialized(data);
    assigns \result \from data, data[0];
    ensures \valid_read(\result);
*/
#endif
unsigned char *select_offset(unsigned char *data)
{
   return data + data[0];
}

void main(void)
{
   unsigned char data[256];
   Frama_C_make_unknown((char *)data, sizeof(data));
   unsigned char *result = select_offset(data);
}
