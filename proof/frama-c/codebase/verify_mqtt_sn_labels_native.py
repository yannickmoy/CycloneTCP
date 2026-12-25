"""Exhaust every uint16 input against the actual immutable label tables."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--run',type=pathlib.Path,required=True);ap.add_argument('--out',type=pathlib.Path,required=True);args=ap.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();items=json.load((b/'mqtt-sn-labels-contexts.json').open())
profile=run/'mqtt_sn__mqtt_sn_debug.c';src=out/'control.c';code='#include "mqtt_sn/mqtt_sn_debug.c"\n#include <assert.h>\n#include <stdint.h>\n#include <string.h>\n#include <stdio.h>\nint main(void) {\n unsigned calls=0;\n'
for k,item in enumerate(items):
 fn,table,n,maximum=item['fn'],item['table'],item['count'],item['maximum_length']
 code+=f''' {{
 const char *unknown=NULL;
 _Static_assert(arraysize({table})=={n},"Reviewed table size");
 for(unsigned value=0;value<=UINT16_MAX;value++) {{
  const char *actual={fn}((uint16_t)value);calls++;
  assert(actual!=NULL && strlen(actual)<={maximum});
  if(value<{n})assert(actual=={table}[value]);
  else {{
   assert(strcmp(actual,"Unknown")==0);
   if(unknown==NULL)unknown=actual;else assert(actual==unknown);
  }}
 }}
 }}
'''
code+=' assert(calls==131072);printf("actual_calls=%u; full uint16 domain, exact table pointers and Unknown text passed\\n",calls);\n}\n';src.write_text(code)
extra={pathlib.Path(__file__).resolve(),src,profile/'native-command.txt',profile/'config/net_config.h',b/'mqtt-sn-labels-contexts.json'}
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[-1]=str(src);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':131072,'functions':[{'function':x['fn'],'calls':65536,'table_entries':x['count'],'maximum_length':x['maximum_length']} for x in items],'scope':'Actual source; all uint16 values, exact table pointer, bounded NUL-terminated text and stable Unknown fallback address for each function.'})
print('131072 actual MQTT-SN label calls passed.')
