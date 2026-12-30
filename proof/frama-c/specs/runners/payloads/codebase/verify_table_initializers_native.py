"""ASan/UBSan checks of table zeroing and complete object/neighbor frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'table-initializers-contexts.json').open()):
 file,fn,ty,field=t['file'],t['fn'],t['type'],t['field'];work=out/fn;work.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=work/'control.c'
 control.write_text(f'''#include "{file}"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
int main(void) {{
 {ty} objects[3],expected[3];unsigned long count=0;
 for(unsigned seed=0;seed<256;seed++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<2;mode++){{
  unsigned char *p=(unsigned char *)objects;for(size_t i=0;i<sizeof(objects);i++)p[i]=(unsigned char)(mode?seed+37*i:seed);
  memcpy(expected,objects,sizeof objects);
  unsigned char *bytes=(unsigned char *)expected[slot].{field};for(size_t i=0;i<sizeof(expected[slot].{field});i++)bytes[i]=0;
  assert({fn}(&objects[slot])==NO_ERROR);count++;assert(memcmp(objects,expected,sizeof objects)==0);
  assert({fn}(&objects[slot])==NO_ERROR);count++;assert(memcmp(objects,expected,sizeof objects)==0);
 }}
 {ty} fresh;assert({fn}(&fresh)==NO_ERROR);count++;const unsigned char *bytes=(const unsigned char *)fresh.{field};for(size_t i=0;i<sizeof(fresh.{field});i++)assert(bytes[i]==0);
 assert(count==3073);printf("actual_calls=%lu; table_bytes=%zu; zero bytes including padding and complete frames passed\\n",count,sizeof(fresh.{field}));
}}
''')
 extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(work/'inputs-before.json',before);a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')]
 try:v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+); table_bytes=(\d+);',text);assert m;result={'function':fn,'actual_calls':int(m[1]),'table_bytes':int(m[2]),'scope':'All256 constant/patterned byte seeds, three object-array slots, repeated initialization and initially unwritten table. Independent byte-loop expected table; full object-array comparison including all padding and neighbors.'};v.write_json(work/'result.json',result);results.append(result);print(fn,text,flush=True)
v.write_json(out/'result.json',results)
