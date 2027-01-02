/* Shows that lldpDot3SetLocalPowerViaMdi drops the caller's pd4pid bit and sends stale
   buffer bits instead. Real lldp_ext_dot3.c and lldp_tlv.c; flag update stubbed.
   Exit 0 when the first extension byte depends only on the caller's values. */
#include <stdio.h>
#include <string.h>
#include "core/net.h"
#include "lldp/lldp.h"
#include "lldp/lldp_ext_dot3.h"
void lldpSomethingChangedLocal(LldpAgentContext *context) { (void) context; }
void osAcquireMutex(OsMutex *mutex) { (void) mutex; }
void osReleaseMutex(OsMutex *mutex) { (void) mutex; }
static LldpAgentContext agent;
static LldpPortEntry port;
static uint8_t byte(int stale, int pd4pid)
{
   LldpDot3DllClassExt ext;
   memset(&agent, 0, sizeof(agent));
   memset(&port, 0, sizeof(port));
   memset(&ext, 0, sizeof(ext));
   ext.pd4pid = pd4pid;
   memset(agent.lldpdu.data, stale, sizeof(agent.lldpdu.data));
   agent.numPorts = 1;
   agent.ports = &port;
   if(lldpDot3SetLocalPowerViaMdi(&agent, 1, 0, 1, 1, &ext, NULL)) return 0xEE;
   return port.txInfo.data[2 + 4 + 3];   /* TLV header, OUI+subtype, three basic fields */
}
int main(void)
{
   int bad = 0, stale, bit;
   for(bit = 0; bit < 2; bit++) for(stale = 0; stale < 256; stale += 255)
   {
      uint8_t got = byte(stale, bit), want = (uint8_t) (bit << 2);
      printf("pd4pid=%d, old buffer bytes 0x%02X: sent 0x%02X, expected 0x%02X%s\n", bit, stale, got, want, got == want ? "" : "  WRONG");
      bad |= got != want;
   }
   return bad;
}
