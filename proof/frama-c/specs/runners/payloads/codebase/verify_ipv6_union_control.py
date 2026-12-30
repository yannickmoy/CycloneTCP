"""Replay false union-view preservation posts and the original-code counterexample."""
import argparse,pathlib,json,sys,re,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();parent=args.candidate.resolve();w=args.out.resolve();w.mkdir();jobs=[];extra={pathlib.Path(__file__),parent/'independent/command.json',run/'run-inputs.json',run/'why3.conf',run/'ipv6__ipv6.c/native-command.txt',run/'ipv6__ipv6.c/config/net_config.h'}|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'))
for kind,field,last in [('byte','b',15),('word','w',7)]:
 d=w/kind;view=d/'view';view.mkdir(parents=True)
 for p in (parent/'view').rglob('*.[ch]'):
  dst=view/p.relative_to(parent/'view');dst.parent.mkdir(parents=True,exist_ok=True);s=p.read_text().replace(str(parent/'view'),str(view))
  if p.name in ['ipv6.c','ipv6.h']:
   i=s.index('error_t ipv6StringToAddr(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();contract=s[a:z];contract=contract.replace(r' requires \valid(ipAddr);',r' requires \valid(ipAddr);'+'\n'+r' requires \initialized(ipAddr->'+field+'+(0 .. '+str(last)+'));');contract=contract.replace('*/',' ensures view_preserved: ipAddr->'+field+r'[0]==\old(ipAddr->'+field+'[0]);\n*/');s=s[:a]+contract+s[z:]
  dst.write_text(s)
 cmd=json.load((parent/'independent/command.json').open());cmd=[x.replace(str(parent/'view'),str(view)) for x in cmd];cmd[cmd.index('-wp-report-json')+1]=str(d/'report.json');cmd[cmd.index('-wp-session')+1]=str(d/'session');cmd+=['-wp-prop','view_preserved'];jobs.append((kind,d,cmd));extra|=set(view.rglob('*.[ch]'))
d=w/'native';d.mkdir();control=d/'control.c';control.write_text(r'''#include "core/net.h"
#include "ipv6/ipv6.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
int main(void){
 Ipv6Addr address;memset(&address,0xa5,sizeof address);unsigned before=address.b[0],word_before=address.w[0];error_t error=ipv6StringToAddr("::",&address);
 assert(error==NO_ERROR && before==165 && address.b[0]==0 && word_before==42405 && address.w[0]==0);for(unsigned i=0;i<16;i++)assert(address.b[i]==0);
 printf("error=0; byte_before=%u; byte_after=%u; word_before=%u; word_after=%u; shared union storage changed in the original implementation\n",before,(unsigned)address.b[0],word_before,(unsigned)address.w[0]);
}
''');extra.add(control);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);result={}
try:
 for kind,d,cmd in jobs:
  v.command_run(cmd,d);g=json.load((d/'report.json').open());assert len(g)==1;assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==['1'];result[kind+'_false_preservation_proved']=g[0]['passed']
 d=w/'native';a=shlex.split((run/'ipv6__ipv6.c/native-command.txt').read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ipv6/ipv6.c',str(r.parent/'Common/cpu_endian.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');assert 'byte_before=165; byte_after=0; word_before=42405; word_after=0;' in (d/'run.log').read_text();result['native_shared_storage_changed']=True;result['Typed_union_counterexample_reproduced']=result['byte_false_preservation_proved'] and not result['word_false_preservation_proved'];v.write_json(w/'result.json',result);print(result,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
