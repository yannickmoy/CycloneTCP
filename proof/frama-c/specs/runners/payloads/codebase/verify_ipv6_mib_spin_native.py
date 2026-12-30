"""ASan/UBSan actual MIB setter/helper calls, signed boundaries and packed inputs."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'ipv6-mib-spin-contexts.json').open()):
 file,fn,ty,glob,field,counter=[t[k] for k in ['file','fn','type','global_name','field','counter']];d=out/fn;d.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=d/'control.c'
 definition=re.findall(r'^'+re.escape(ty)+r'\s+'+re.escape(glob)+r'\s*;', (r/t['module']).read_text(), re.M);assert len(definition)==1
 v.write_json(d/'global-definition.json',{'source':t['module'],'source_sha256':v.digest(r/t['module']),'definition':definition[0],'scope':'Exact original module global definition compiled here; unrelated descriptor/function-pointer tables omitted from this native test translation unit.'})
 control.write_text(f'''#include "{file}"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
{definition[0]}
_Static_assert(IPV6_SUPPORT==ENABLED && {t['flag']}==ENABLED && sizeof(MibVariant)==8 && _Alignof(MibVariant)==1 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed feature and type layout");
static unsigned long calls;
static void check(int32_t old,int32_t supplied,bool_t commit,unsigned seed,unsigned slot){{
 unsigned char bytes[16],before[16];memset(bytes,seed,sizeof bytes);
 MibVariant *value=(MibVariant *)(void *)(bytes+slot);value->integer=supplied;
 memset(&{glob},seed,sizeof {glob});{counter}=old;
 {ty} expected;memcpy(&expected,&{glob},sizeof expected);memcpy(before,bytes,sizeof bytes);
 int64_t next=old;
 if(commit && old==supplied){{next=old<0?0:(int64_t)old+1;if(next>INT32_MAX)next=0;}}
 int32_t n=(int32_t)next;memcpy((unsigned char *)&expected+offsetof({ty},{field}),&n,sizeof n);
 error_t error={fn}(NULL,NULL,SIZE_MAX,value,0,commit);calls++;
 assert(error==(old==supplied?NO_ERROR:ERROR_INCONSISTENT_VALUE));
 assert(memcmp(&expected,&{glob},sizeof expected)==0 && memcmp(before,bytes,sizeof bytes)==0);
}}
int main(void){{
 const bool_t commits[]={{0,1,-1,INT_MIN}};
 for(uint32_t bits=0;bits<65536;bits++){{
  uint32_t pattern=bits*65537U;int32_t old;memcpy(&old,&pattern,4);
  for(unsigned match=0;match<2;match++)for(unsigned c=0;c<4;c++)for(unsigned slot=0;slot<2;slot++){{
   uint32_t other=match?pattern:~pattern;int32_t supplied;memcpy(&supplied,&other,4);
   check(old,supplied,commits[c],bits,slot);
  }}
 }}
 const int32_t edges[]={{INT32_MIN,INT32_MIN+1,-1,0,1,INT32_MAX-1,INT32_MAX}};
 for(unsigned a=0;a<7;a++)for(unsigned z=0;z<7;z++)for(unsigned c=0;c<4;c++)check(edges[a],edges[z],commits[c],a*17+z,3);
 MibVariant fresh;fresh.integer=4;{counter}=4;
 assert({fn}(NULL,NULL,0,&fresh,SIZE_MAX,INT_MAX)==NO_ERROR && {counter}==5 && fresh.integer==4);calls++;
 assert(calls==1048773UL);printf("actual_calls=%lu; full object/input frames, signed patterns/boundaries, all commit branches, packed offsets and fresh input passed\\n",calls);
}}
''')
 extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mibs/mib_common.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);v.write_json(d/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(d/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==1048773;res={'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True};v.write_json(d/'result.json',res);results.append(res);print(fn,text,flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual wrapper, existing patched helper and module global; exhaustive65536 repeated-halfword bit patterns, equal/complement supplied values, commits0/1/-1/INT_MIN, offsets0/1; cross product seven signed boundaries at offset3; fresh value with unwritten tail. Whole global/input byte frames and independent int64 oracle.'})
