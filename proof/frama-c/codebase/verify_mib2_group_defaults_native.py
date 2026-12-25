"""Validate literal defaults and complete object/neighbor frames for MIB-II groups."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'mib2-group-defaults-contexts.json').open()):
 file,fn,ty=t['file'],t['fn'],t['type'];work=out/fn;work.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=work/'control.c';pins=''.join(f'_Static_assert(({t["fields"][k]})=={value},"Reviewed {k} value");\n' for k,value in t['expected'].items());patch=''.join(f'  int32_t expected_{k}={value};memcpy((unsigned char *)&expected[slot]+offsetof({ty},{k}),&expected_{k},sizeof expected_{k});\n' for k,value in t['expected'].items());fresh=''.join(f' assert(fresh.{k}=={value});\n' for k,value in t['expected'].items())
 control.write_text(f'''#include "{file}"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(MIB2_SUPPORT==ENABLED,"Substantive MIB-II profile");
{pins}
int main(void) {{
 {ty} objects[3],expected[3];unsigned long count=0;
 for(unsigned seed=0;seed<256;seed++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<2;mode++){{
  unsigned char *p=(unsigned char *)objects;for(size_t i=0;i<sizeof(objects);i++)p[i]=(unsigned char)(mode?seed+37*i:seed);
  memcpy(expected,objects,sizeof objects);
{patch}
  {fn}(&objects[slot]);count++;assert(memcmp(objects,expected,sizeof objects)==0);
  {fn}(&objects[slot]);count++;assert(memcmp(objects,expected,sizeof objects)==0);
 }}
 {ty} fresh;{fn}(&fresh);count++;
{fresh}
 assert(count==3073);printf("actual_calls=%lu; literal scalar defaults, full object/neighbor frames and fresh output passed\\n",count);
}}
''')
 extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(work/'inputs-before.json',before);a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')]
 try:v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;result={'function':fn,'actual_calls':int(m[1]),'expected':t['expected'],'scope':'All256 constant/patterned byte seeds, three array slots, repeated calls and initially unwritten group. Literal int32 values patched into an expected byte snapshot by offsets; complete object-array comparison includes untouched counters, padding and neighbors. Compile-time checks pin configured constants.'};v.write_json(work/'result.json',result);results.append(result);print(fn,text,flush=True)
v.write_json(out/'result.json',results)
