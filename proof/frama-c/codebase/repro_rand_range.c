/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Runtime-safety reproduction using the unchanged production implementation. */
#include "core/net_misc.c"

int main(void)
{
   NetContext context = {0};
   return (int) netGenerateRandRange(&context, 0, UINT32_MAX);
}
