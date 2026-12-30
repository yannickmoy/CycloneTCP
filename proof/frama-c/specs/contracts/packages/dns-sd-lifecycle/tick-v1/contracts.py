"""Guard the unconditional prefix and state a separate no-action scope.

Active callback-dependent storage/effects remain unresolved; there is no
whole-array entry initialization requirement.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
slot = "context->services[j]"
state = rf"(\valid_read(&{slot}.state) && \initialized(&{slot}.state))"
unknown = (
    f"({slot}.state != MDNS_STATE_INIT && {slot}.state != MDNS_STATE_PROBING && "
    f"{slot}.state != MDNS_STATE_ANNOUNCING && {slot}.state != MDNS_STATE_IDLE)"
)
stopped = (
    rf"({slot}.state == MDNS_STATE_INIT && \valid_read(&context->running) && "
    rf"\initialized(&context->running) && context->running == 0)"
)
idle = (
    rf"({slot}.state == MDNS_STATE_IDLE && \valid_read(&{slot}.conflict) && "
    rf"\initialized(&{slot}.conflict) && {slot}.conflict == 0)"
)
quiet_slot = (
    rf"(\valid_read(&{slot}.instanceName[0]) && \initialized(&{slot}.instanceName[0]) && "
    rf"({slot}.instanceName[0] == 0 || (\valid_read(&{slot}.serviceName[0]) && "
    rf"\initialized(&{slot}.serviceName[0]) && ({slot}.serviceName[0] == 0 || "
    rf"({state} && ({unknown} || {stopped} || {idle}))))))"
)
quiet = rf"(context != \null && (\forall integer j; 0 <= j < context->numServices ==> {quiet_slot}))"
TEXT = rf"""function dnsSdResponderTick:
  contract:
    requires interface_readable: context != \null ==> \valid_read(&context->interface);
    requires interface_initialized: context != \null ==> \initialized(&context->interface);
    requires count_readable: context != \null ==> \valid_read(&context->numServices);
    requires count_initialized: context != \null ==> \initialized(&context->numServices);
    requires list_readable: context != \null && context->numServices > 0 ==> \valid_read(&context->services);
    requires list_initialized: context != \null && context->numServices > 0 ==> \initialized(&context->services);
    requires actual_clock_initialized: context != \null ==> \initialized(&systemTicks);
    terminates context == \null || {quiet};
    exits \true;
    behavior absent:
      assumes context == \null;
      assigns \nothing;
      exits \false;
    behavior empty:
      assumes context != \null && context->numServices == 0;
      assigns \nothing;
      exits \false;
    behavior nonempty:
      assumes context != \null && context->numServices > 0;
    behavior quiet:
      assumes no_action_slots: {quiet};
      assigns \nothing;
      exits \false;
    complete behaviors absent, empty, nonempty;
    disjoint behaviors absent, empty, nonempty;
"""

if __name__ == "__main__":
    out = HERE / "tick.acsl"
    assert not out.exists()
    out.write_text(TEXT)
