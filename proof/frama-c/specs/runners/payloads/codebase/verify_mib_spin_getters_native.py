"""Native MIB integer getter checks, full frames and packed/member aliases."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'mib-spin-getters-contexts.json').open()):
 file,fn,ty,glob,field,counter=[t[k] for k in ['file','fn','type','global_name','field','counter']];d=out/fn;d.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=d/'control.c';definition=re.findall(r'^'+re.escape(ty)+r'\s+'+re.escape(glob)+r'\s*;', (r/t['module']).read_text(),re.M);assert len(definition)==1;v.write_json(d/'global-definition.json',{'source':t['module'],'source_sha256':v.digest(r/t['module']),'definition':definition[0]})
 control.write_text(f'''#include "{file}"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
{definition[0]}
_Static_assert({t['flag']}==ENABLED && sizeof(MibVariant)==8 && _Alignof(MibVariant)==1 && sizeof(int32_t)==4,"Reviewed enabled feature and layout");
static unsigned long calls;
static void check(int32_t old,unsigned seed,unsigned slot,unsigned lp){{
 unsigned char bytes[16],expected[16];memset(bytes,seed,sizeof bytes);memcpy(expected,bytes,sizeof bytes);memcpy(expected+slot,&old,4);
 memset(&{glob},seed,sizeof {glob});{counter}=old;unsigned char global_before[sizeof {glob}];memcpy(global_before,&{glob},sizeof {glob});
 size_t length=SIZE_MAX;error_t e={fn}(NULL,NULL,SIZE_MAX,(MibVariant *)(void *)(bytes+slot),lp?&length:NULL);calls++;
 assert(e==NO_ERROR && length==SIZE_MAX && memcmp(expected,bytes,sizeof bytes)==0 && memcmp(global_before,&{glob},sizeof {glob})==0);
}}
int main(void){{
 unsigned slots[]={{0,1,3}};
 for(uint32_t bits=0;bits<65536;bits++){{uint32_t pattern=bits*65537U;int32_t old;memcpy(&old,&pattern,4);for(unsigned slot=0;slot<3;slot++)for(unsigned lp=0;lp<2;lp++)check(old,bits,slots[slot],lp);}}
 int32_t edges[]={{INT32_MIN,INT32_MIN+1,-1,0,1,INT32_MAX-1,INT32_MAX}};for(unsigned i=0;i<7;i++)for(unsigned slot=0;slot<3;slot++)for(unsigned lp=0;lp<2;lp++)check(edges[i],i,slots[slot],lp);
 MibVariant fresh;size_t untouched;{counter}=INT32_MIN;assert({fn}(NULL,NULL,0,&fresh,&untouched)==NO_ERROR && fresh.integer==INT32_MIN);calls++;
 for(uint32_t bits=0;bits<65536;bits++){{uint32_t pattern=bits*65537U;int32_t old;memcpy(&old,&pattern,4);memset(&{glob},bits,sizeof {glob});{counter}=old;unsigned char saved[sizeof {glob}];memcpy(saved,&{glob},sizeof saved);assert({fn}(NULL,NULL,SIZE_MAX,(MibVariant *)(void *)&{counter},NULL)==NO_ERROR);assert(memcmp(saved,&{glob},sizeof saved)==0);calls++;}}
 assert(calls==458795UL);printf("actual_calls=%lu; signed patterns/boundaries, packed offsets, exact counter alias, fresh output, ignored length and complete frames\\n",calls);
}}
''')
 extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);v.write_json(d/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(d/'run.log').read_text();assert 'actual_calls=458795;' in text;res={'function':fn,'actual_calls':458795,'inputs_unchanged':True};v.write_json(d/'result.json',res);results.append(res);print(fn,text,flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual getter and exact module global;65536 signed patterns, packed offsets0/1/3, NULL/nonnull ignored valueLen, seven signed boundaries, fresh integer-only output and65536 exact source-counter aliases. Complete global/output frames; no helper stub.'})
