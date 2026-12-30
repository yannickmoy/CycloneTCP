#include "core/net.h"
#include "mqtt_sn/mqtt_sn_debug.h"
#include <assert.h>
#include <stdio.h>
int main(void)
{
   assert(mqttSnDumpPingReq(NULL,0)==NO_ERROR);
   assert(mqttSnDumpPingReq(NULL,SIZE_MAX)==NO_ERROR);
   puts("TRACE_OFF unused_pointer2 PASS");
   return 0;
}
