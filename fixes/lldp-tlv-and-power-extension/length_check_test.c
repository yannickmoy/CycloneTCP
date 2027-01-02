/* Exit 0 when a length that does not fit the 9-bit field is refused and the unit is unchanged. */
#include "core/net.h"
#include "lldp/lldp.h"
#include "lldp/lldp_tlv.h"
#include <stdio.h>
#include <stdlib.h>
static LldpDataUnit u; static uint8_t big[1500];
int main(int c, char **v)
{
   LldpTlv t; error_t e, error; (void)c;
   if(v[1][0] == 'w') { e = lldpSetTlv(&u, 5, 0, big, SIZE_MAX - 1, TRUE); error = e; printf("wrap: err %d len %zu\n", e, u.length); }
   else if(v[1][0] == 'o') { e = lldpSetOrgDefTlv(&u, 0x80C2, 1, 0, big, SIZE_MAX - 5, TRUE); error = e; printf("orgwrap: err %d len %zu\n", e, u.length); }
   else { e = lldpSetTlv(&u, 5, 0, big, 600, TRUE); error = e; printf("set 600: err %d unit %zu\n", e, u.length);
          e = lldpGetFirstTlv(&u, &t); printf("read back: err %d length %zu\n", e, t.length); }
   return !(u.length == 0 && error == ERROR_INVALID_LENGTH);
}
