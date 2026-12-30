#include "coap/coap_option.h"
#include "coap/coap_debug.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(void)
{
   CoapParamName entries[] = {{1, "first"}, {1, "second"}, {255, "last"}, {2, NULL}};
   for(unsigned value = 0; value < 512; value++)
   {
      const char *name = coapGetParamName(value, entries, 4);
      if(value == 1) assert(name == entries[0].name);
      else if(value == 255) assert(name == entries[2].name);
      else if(value == 2) assert(name == NULL);
      else assert(strcmp(name, "Unknown") == 0);
   }
   assert(strcmp(coapGetParamName(1, NULL, 0), "Unknown") == 0);
   puts("CoAP lookup regression calls=513; large-count termination is source-derived");
}
