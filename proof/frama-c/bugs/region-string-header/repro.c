/* SPDX-License-Identifier: GPL-2.0-or-later */
/* No string operation is called; including the header triggers the failure. */
#ifdef INCLUDE_STRING_MODEL
#include <string.h>
#endif

/*@ assigns \nothing; ensures \result == value; */
int regionProbe(int value)
{
   return value;
}
