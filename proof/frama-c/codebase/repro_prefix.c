#include "core/net.h"
#include "ipv4/ipv4_misc.h"
#include <stdlib.h>
int main(int argc, char **argv)
{
   size_t length = argc > 1 ? strtoul(argv[1], 0, 10) : 1;
   volatile bool_t result = ipv4CompPrefix(0, 0, length);
   (void) result;
   return 0;
}
