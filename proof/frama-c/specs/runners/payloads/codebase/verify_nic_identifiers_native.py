"""Exercise actual identifier getters over every scalar value in fixed parent layouts."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__nic.c';src=profile/'native-command.txt';h=out/'control.c';code='''#include "core/nic.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
 unsigned long calls=0;
'''
for item in json.load((b/'nic-identifiers-contexts.json').open()):
 fn,field,maximum=item['fn'],item['field'],item['max'];code+=''' {
 NetContext net={0};NetInterface pool[3]={0};net.numInterfaces=3;net.interfaces=pool;pool[0].netContext=&net;
 NetContext empty;NetInterface single;empty.numInterfaces=0;single.netContext=&empty;
 for(uint32_t value=0;value<=@MAX@;value++) {
  pool[0].parent=NULL;pool[0].@FIELD@=value;
  assert(@FN@(&pool[0])==value);calls++;
  pool[0].@FIELD@=0;pool[0].parent=&pool[1];pool[1].parent=NULL;pool[1].@FIELD@=value;
  assert(@FN@(&pool[0])==value);calls++;
  pool[1].@FIELD@=0;pool[1].parent=&pool[2];pool[2].parent=NULL;pool[2].@FIELD@=value;
  assert(@FN@(&pool[0])==value);calls++;
  pool[2].parent=&pool[0];assert(@FN@(&pool[0])==value);calls++;
  pool[0].parent=&pool[0];pool[0].@FIELD@=value;
  assert(@FN@(&pool[0])==value);calls++;
  pool[0].parent=&pool[1];pool[1].parent=NULL;pool[1].@FIELD@=17;
  assert(@FN@(&pool[0])==(value ? value : 17));calls++;
  single.@FIELD@=value;assert(@FN@(&single)==value);calls++;
  assert(pool[0].@FIELD@==value && pool[1].@FIELD@==17 && pool[2].@FIELD@==value);
  assert(pool[0].parent==&pool[1] && pool[1].parent==NULL && pool[2].parent==&pool[0]);
  assert(net.numInterfaces==3 && net.interfaces==pool && empty.numInterfaces==0 && single.@FIELD@==value);
 }
 }
'''.replace('@FN@',fn).replace('@FIELD@',field).replace('@MAX@',str(maximum))
code+=' assert(calls==919296UL);printf("calls=%lu; terminal, inherited, cycle, self-cycle, precedence and zero-count cases passed for every field value\\n",calls);\n}\n';h.write_text(code);a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(h);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];extra={src,h,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'nic-identifiers-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':919296,'scope':'Every uint8 switch-port value and uint16 VLAN/VMAN value in seven fixed parent layouts. Expected values are explicit per layout; no replacement traversal oracle. Counts zero and three, including cyclic/terminal chains; not exhaustive graph/count coverage.'});assert before==after;print((out/'run.log').read_text())
