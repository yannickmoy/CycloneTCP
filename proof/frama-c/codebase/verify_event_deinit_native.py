"""Check actual no-RTOS deinitializers and complete byte frames under ASan/UBSan."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'event-deinit-contexts.json').open()):
 file,fn,typ=t['file'],t['fn'],t['type'];d=out/fn;d.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=d/'control.c'
 control.write_text(f'''#include "{file}"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
#ifndef _OS_PORT_NONE_H
#error Requires actual no-RTOS event deletion
#endif
int main(void){{
 unsigned calls=0;{typ} fresh;
 {fn}(NULL);calls++;{fn}(&fresh);calls++;
 for(size_t j=0;j<sizeof fresh;j++)assert(((unsigned char *)&fresh)[j]==0);
 struct {{ unsigned char before[16];{typ} values[3];unsigned char after[16]; }} bundle;
 unsigned char expected[sizeof bundle];
 for(unsigned seed=0;seed<256;seed++)for(unsigned mode=0;mode<2;mode++)for(unsigned slot=0;slot<3;slot++){{
  unsigned char *bytes=(unsigned char *)&bundle;
  for(size_t j=0;j<sizeof bundle;j++)bytes[j]=(unsigned char)(mode?seed+37*j:seed);
  memcpy(expected,&bundle,sizeof bundle);size_t offset=(unsigned char *)&bundle.values[slot]-bytes;
  memset(expected+offset,0,sizeof({typ}));
  for(unsigned repeat=0;repeat<2;repeat++){{{fn}(&bundle.values[slot]);calls++;assert(memcmp(expected,&bundle,sizeof bundle)==0);}}
  {fn}(NULL);calls++;assert(memcmp(expected,&bundle,sizeof bundle)==0);
 }}
 assert(calls==4610);printf("actual_calls=%u; object_bytes=%zu; NULL, fresh event, all byte patterns, repeated clears and complete frames passed\\n",calls,sizeof({typ}));
}}
''')
 helper=r.parent/'Common/os_port_none.c';extra={native,control,helper,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a += [str(helper),'-O1','-g','-fno-builtin-memset','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);v.write_json(d/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(d/'run.log').read_text();assert 'actual_calls=4610;' in text;res={'function':fn,'actual_calls':4610,'inputs_unchanged':True};v.write_json(d/'result.json',res);results.append(res);print(fn,text,flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual function and Common no-RTOS osDeleteEvent bodies; NULL, fresh unwritten event/context, all 256 constant/patterned byte seeds, three object positions, repeated clearing, complete surrounding frames. ASan/UBSan. No replacement function, general RTOS resource-deletion or synchronization claim.'})
