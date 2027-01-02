/* Assumed: taking or releasing the stack's lock changes no data (single task in this analysis). */
#include "core/net.h"
/*@ terminates \true; exits \false; assigns \nothing; */ void netLock(NetContext *context);
/*@ terminates \true; exits \false; assigns \nothing; */ void netUnlock(NetContext *context);
