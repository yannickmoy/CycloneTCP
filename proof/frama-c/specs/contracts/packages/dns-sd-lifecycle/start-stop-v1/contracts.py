"""Guarded per-field Start/Stop candidates, no loop assumptions or whole-object init."""
from pathlib import Path
HERE=Path(__file__).resolve().parent

def contract(name,value):
 return rf'''function {name}:
  contract:
    requires network_readable: context != \null ==> \valid_read(&context->netContext);
    requires network_initialized: context != \null ==> \initialized(&context->netContext);
    requires count_readable: context != \null ==> \valid_read(&context->numServices);
    requires count_initialized: context != \null ==> \initialized(&context->numServices);
    requires running_writable: context != \null ==> \valid(&context->running);
    requires network_helper_domain: context != \null ==> \valid_read(context->netContext);
    requires list_readable: context != \null && context->numServices > 0 ==> \valid_read(&context->services);
    requires list_initialized: context != \null && context->numServices > 0 ==> \initialized(&context->services);
    requires reached_states_writable: context != \null && context->numServices > 0 ==> (\forall integer j; 0 <= j < context->numServices ==> \valid(&context->services[j].state));
    requires states_preserve_live_fields: context != \null && context->numServices > 0 ==> (\forall integer j; 0 <= j < context->numServices ==> \separated(&context->services[j].state, &context->netContext, &context->numServices, &context->services, &context->running));
    terminates \true;
    exits \false;
    behavior absent:
      assumes context == \null;
      assigns \nothing;
      ensures invalid: \result == ERROR_INVALID_PARAMETER;
    behavior empty:
      assumes context != \null && context->numServices == 0;
      assigns context->running \from indirect: context, indirect: context->netContext, indirect: context->numServices;
      ensures success: \result == NO_ERROR;
      ensures running_value: context->running == {value};
      ensures running_initialized: \initialized(&context->running);
    behavior populated:
      assumes context != \null && context->numServices > 0;
      assigns context->running \from indirect: context, indirect: context->netContext, indirect: context->numServices, indirect: context->services;
      assigns context->services[0 .. context->numServices - 1].state \from indirect: context, indirect: context->netContext, indirect: context->numServices, indirect: context->services;
      ensures success: \result == NO_ERROR;
      ensures running_value: context->running == {value};
      ensures running_initialized: \initialized(&context->running);
      ensures reset_states: \forall integer j; 0 <= j < \old(context->numServices) ==> \old(context->services)[j].state == MDNS_STATE_INIT;
      ensures initialized_states: \forall integer j; 0 <= j < \old(context->numServices) ==> \initialized(&\old(context->services)[j].state);
    complete behaviors absent, empty, populated;
    disjoint behaviors absent, empty, populated;
'''

if __name__=='__main__':
 for name,value,filename in [('dnsSdResponderStart','TRUE','start.acsl'),('dnsSdResponderStop','FALSE','stop.acsl')]:
  p=HERE/filename;assert not p.exists();p.write_text(contract(name,value))
 p=HERE/'lifecycle.acsl';assert not p.exists();p.write_text((HERE/'start.acsl').read_text()+'\n'+(HERE/'stop.acsl').read_text()+'\n'+(HERE/'mutex.acsl').read_text())
