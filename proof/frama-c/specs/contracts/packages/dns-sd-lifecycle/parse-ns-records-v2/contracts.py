"""Guard actual prefix reads; quiet no-write scope, active API remains incomplete."""
from pathlib import Path
HERE=Path(__file__).resolve().parent
ctx='interface->dnsSdResponderContext';non=rf'{ctx} != \null';slot=f'{ctx}->services[j]'
quietslot=rf'(\valid_read(&{slot}.instanceName[0]) && \initialized(&{slot}.instanceName[0]) && ({slot}.instanceName[0] == 0 || (\valid_read(&{slot}.serviceName[0]) && \initialized(&{slot}.serviceName[0]) && {slot}.serviceName[0] == 0)))'
quiet=rf'({non} && (\forall integer j; 0 <= j < {ctx}->numServices ==> {quietslot}))'
requirements=[r'    requires interface_nonnull: interface != \null;']
def read(name,field,guard=None):
 for suffix,term in [('readable',rf'\valid_read(&{field})'),('initialized',rf'\initialized(&{field})')]:requirements.append(f'    requires {name}_{suffix}: '+(f'{guard} ==> 'if guard else'')+term+';')
read('responder_pointer',ctx);read('count',ctx+'->numServices',non);read('list_pointer',ctx+'->services',non+f' && {ctx}->numServices > 0')
TEXT='function dnsSdResponderParseNsRecords:\n  contract:\n'+'\n'.join(requirements)+rf"""
    terminates {ctx} == \null || {quiet};
    exits \true;
    behavior absent:
      assumes {ctx} == \null;
      assigns \nothing;
      exits \false;
    behavior empty:
      assumes {non} && {ctx}->numServices == 0;
      assigns \nothing;
      exits \false;
    behavior nonempty:
      assumes {non} && {ctx}->numServices > 0;
    behavior quiet:
      assumes no_records: {quiet};
      assigns \nothing;
      exits \false;
    complete behaviors absent, empty, nonempty;
    disjoint behaviors absent, empty, nonempty;
"""
if __name__=='__main__':
 p=HERE/'authority.acsl';assert not p.exists();p.write_text(TEXT)
