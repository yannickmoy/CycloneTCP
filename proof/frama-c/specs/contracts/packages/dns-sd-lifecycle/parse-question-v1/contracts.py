"""Guard reached prefix fields; preserve quiet/NULL returns without active helper closure.
Measured little-endian profile only: qclass QU bit is raw bit7.
"""
from pathlib import Path
HERE=Path(__file__).resolve().parent
ctx="interface->dnsSdResponderContext"
non=f"{ctx} != \\null"
slot=f"{ctx}->services[j]"
badclass="((question->qclass & 65407) != 256 && (question->qclass & 65407) != 65280)"
quietslot=rf"(\valid_read(&{slot}.instanceName[0]) && \initialized(&{slot}.instanceName[0]) && ({slot}.instanceName[0] == 0 || (\valid_read(&{slot}.serviceName[0]) && \initialized(&{slot}.serviceName[0]) && ({slot}.serviceName[0] == 0 || (\valid_read(&{slot}.state) && \initialized(&{slot}.state) && ({slot}.state == MDNS_STATE_INIT || {slot}.state == MDNS_STATE_WAITING || {slot}.state == MDNS_STATE_PROBING || {badclass}))))))"
quiet=rf"({non} && (\forall integer j; 0 <= j < {ctx}->numServices ==> {quietslot}))"
requirements=[r"    requires interface_nonnull: interface != \null;"]
def read(name,field,guard=None):
 for suffix,term in [('readable',rf'\valid_read(&{field})'),('initialized',rf'\initialized(&{field})')]:
  requirements.append(f"    requires {name}_{suffix}: "+(f"{guard} ==> "if guard else"")+term+";")
read('responder_pointer',ctx)
for name,field in [('qclass','question->qclass'),('qtype','question->qtype'),('ttl',ctx+'->ttl'),('udp_pointer','query->udpHeader'),('source_port','query->udpHeader->srcPort'),('count',ctx+'->numServices')]:read(name,field,non)
read('list_pointer',ctx+'->services',non+f' && {ctx}->numServices > 0')
TEXT="function dnsSdResponderParseQuestion:\n  contract:\n"+'\n'.join(requirements)+rf"""
    terminates {ctx} == \null || {quiet};
    exits \true;
    behavior absent:
      assumes {ctx} == \null;
      assigns \result \from indirect: interface, {ctx};
      exits \false;
      ensures absent_no_error: \result == 0;
    behavior empty:
      assumes {non} && {ctx}->numServices == 0;
      assigns \result;
      exits \false;
      ensures empty_no_error: \result == 0;
    behavior nonempty:
      assumes {non} && {ctx}->numServices > 0;
    behavior quiet:
      assumes no_formatting: {quiet};
      assigns \result;
      exits \false;
      ensures quiet_no_error: \result == 0;
    complete behaviors absent, empty, nonempty;
    disjoint behaviors absent, empty, nonempty;
"""
if __name__=='__main__':
 p=HERE/'question.acsl';assert not p.exists();p.write_text(TEXT)
