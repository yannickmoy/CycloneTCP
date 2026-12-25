"""ASan/UBSan actual MIB/OID encoders, capacity and whole-output frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'mib-oid-encode-contexts.json').open()):
 file,fn,maximum=t['file'],t['fn'],t['max_value'];d=out/fn;d.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=d/'control.c'
 control.write_text(f'''#include "{file}"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed integer layouts");
static unsigned long calls;
static unsigned length(uint32_t value){{return value<128?1:value<16384?2:value<2097152?3:value<268435456?4:5;}}
static void check(uint32_t value,size_t start,size_t capacity,unsigned seed){{
 uint8_t bytes[24],expected[24];for(unsigned k=0;k<24;k++)bytes[k]=(uint8_t)(seed+37*k);memcpy(expected,bytes,24);
 size_t pos=start;unsigned n=length(value);int fits=start+n<=capacity;
 if(fits)for(unsigned k=0;k<n;k++){{uint64_t div=1;for(unsigned j=k+1;j<n;j++)div*=128;expected[start+k]=(uint8_t)((value/div)%128+(k+1<n?128:0));}}
 error_t error={fn}(bytes,capacity,&pos,value);calls++;
 assert(error==(fits?NO_ERROR:ERROR_BUFFER_OVERFLOW));assert(pos==(fits?start+n:start));assert(memcmp(bytes,expected,24)==0);
}}
int main(void){{
 const size_t starts[]={{0,1,7}};
 for(uint32_t bits=0;bits<65536;bits++){{
  uint32_t value={('bits' if maximum==65535 else 'bits*65537U')};unsigned n=length(value);
  for(unsigned k=0;k<3;k++){{size_t start=starts[k];check(value,start,start+n-1,bits);check(value,start,start+n,bits);check(value,start,start+n+1,bits);check(value,start,0,bits);}}
 }}
 const uint32_t boundaries[]={{0,1,127,128,129,16383,16384,16385,2097151,2097152,268435455,268435456,UINT32_MAX}};
 unsigned edge_calls=0;
 for(unsigned k=0;k<sizeof boundaries/sizeof boundaries[0];k++)if(boundaries[k]<={maximum}U)for(unsigned j=0;j<3;j++)for(size_t cap=0;cap<7;cap++){{check(boundaries[k],starts[j],cap,k);edge_calls++;}}
 size_t pos=0;assert({fn}(NULL,0,&pos,0)==ERROR_BUFFER_OVERFLOW && pos==0);calls++;
 const size_t readonly=0;assert({fn}(NULL,0,(size_t *)&readonly,128)==ERROR_BUFFER_OVERFLOW && readonly==0);calls++;
 uint8_t unused[1];pos=0;assert({fn}(unused+1,0,&pos,{maximum}U)==ERROR_BUFFER_OVERFLOW && pos==0);calls++;
 pos=SIZE_MAX-5;assert({fn}(NULL,0,&pos,{maximum}U)==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX-5);calls++;
 pos=SIZE_MAX;assert({fn}(NULL,0,&pos,128)==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX);calls++;
 uint8_t fresh[5];pos=0;assert({fn}(fresh,5,&pos,{maximum}U)==NO_ERROR && pos==length({maximum}U));calls++;
 assert(calls==786432UL+edge_calls+6);printf("actual_calls=%lu; value patterns, capacity edges, complete byte frames, NULL/one-past/read-only errors, wrapped-rejected cursor and fresh output passed\\n",calls);
}}
''')
 extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../CycloneCRYPTO/encoding/oid.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);v.write_json(d/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(d/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;res={'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True};v.write_json(d/'result.json',res);results.append(res);print(fn,text,flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual wrappers and OID helper; all65536 ports/repeated-halfword32bit patterns, four capacity modes at three offsets, representable encoding boundaries, NULL/one-past/read-only errors, full output/cursor frames and fresh output. Independent division-based byte oracle. Outside-contract overlap/wrap controls reported separately.'})
