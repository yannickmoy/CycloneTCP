#include "trace.h"
#include "debug.h"
#include "core/net.h"
#include "ppp/ppp.h"
#include "ppp/ppp_debug.h"
#include "ppp/ipcp.h"
#include "endian16.h"
/*@ requires str == \null; terminates \true; exits \false; assigns \result \from ipAddr; ensures valid_read_string(\result); */
char_t *ipv4AddrToString(Ipv4Addr ipAddr, char_t *str);
