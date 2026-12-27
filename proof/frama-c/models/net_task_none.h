/* Specification of the actual Common/os_port_none.c constant-return backend. */
#ifndef PROOF_NET_TASK_NONE_H
#define PROOF_NET_TASK_NONE_H
#include "os_port.h"
#if defined(_OS_PORT_NONE_H)
/*@
 terminates \true;
 exits \false;
 assigns \result \from \nothing;
 ensures \result==1;
*/
OsTaskId osCreateTask(const char_t *name,OsTaskCode taskCode,void *arg,const OsTaskParameters *params);
#endif
#endif
