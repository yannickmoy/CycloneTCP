#include "@ROOT@/proof/frama-c/codebase/config/net_config.h"
#undef PPP_SUPPORT
#define PPP_SUPPORT ENABLED

/* ppp_debug.c is only compiled at debug trace level */
#define PPP_TRACE_LEVEL 5
