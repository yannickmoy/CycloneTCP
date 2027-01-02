/* convertUnixTimeToDate is used through its contract, proved separately in aux/date_month.c. */
/* Every 32-bit time; the output buffer has exactly the size the syslog header reserves. */
#include <__fc_builtin.h>
#include "syslog/syslog_client_misc.h"
void eva_main(void) { char_t out[16]; syslogClientFormatTimestamp((time_t) Frama_C_unsigned_int_interval(0, 0xFFFFFFFF), out); }
