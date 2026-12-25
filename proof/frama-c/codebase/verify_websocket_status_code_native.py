"""Exhaustive uint16 validation of the actual WebSocket status predicate."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'web_socket__web_socket_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "web_socket/web_socket_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
 unsigned calls=0,accepted=0;
 const unsigned listed[]={1000,1001,1002,1003,1007,1008,1009,1010,1011};
 for(unsigned code=0;code<=UINT16_MAX;code++) {
  unsigned expected=code>=3000;
  for(unsigned k=0;k<sizeof listed/sizeof listed[0];k++)if(code==listed[k])expected=1;
  bool_t actual=webSocketCheckStatusCode((uint16_t)code);assert(actual==(bool_t)expected);accepted+=actual;calls++;
 }
 assert(calls==65536 && accepted==62545);printf("actual_calls=%u; accepted=%u; exhaustive status-code domain passed\n",calls,accepted);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+); accepted=(\d+);',text);assert m and int(m[1])==65536 and int(m[2])==62545;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'accepted_codes':int(m[2]),'inputs_unchanged':True,'scope':'Every uint16 value. Independent numeric table plus >=3000 reference; exact TRUE/FALSE result. ASan/UBSan.'});print(text)
