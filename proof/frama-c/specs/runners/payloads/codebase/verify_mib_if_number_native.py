"""ASan/UBSan interface-count conversion and frame checks using the actual private context getter."""
import argparse,pathlib,json,sys,shlex,re,concurrent.futures
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';jobs=[]
for fn in ['ifMibGetIfNumber','mib2GetIfNumber']:
 d=w/fn;d.mkdir();unit=proof/fn/'original-unit.c';control=d/'control.c';control.write_text(f'''#include "{unit}"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(int32_t)==4 && sizeof(MibVariant)==8 && _Alignof(MibVariant)==1 && sizeof(size_t)==8,"Reviewed layout");
static unsigned long calls;
static NetContext ctx,expected_context;
static int32_t oracle(uint32_t n){{return n<=INT32_MAX?(int32_t)n:-1-(int32_t)(UINT32_MAX-n);}}
static void check(uint32_t n,unsigned seed,unsigned slot,unsigned ignored_alias){{
 union {{unsigned char bytes[16];MibVariant zero;struct __attribute__((packed)) {{unsigned char pad;MibVariant value;}} one;struct __attribute__((packed)) {{unsigned char pad[3];MibVariant value;}} three;}} storage;
 unsigned char *bytes=storage.bytes,expected[16];MibVariant *out=slot==0?&storage.zero:slot==1?&storage.one.value:&storage.three.value;assert((unsigned char *)(void *)out==bytes+slot);memset(bytes,seed,16);memcpy(expected,bytes,16);int32_t value=oracle(n);memcpy(expected+slot,&value,4);ctx.numInterfaces=n;expected_context.numInterfaces=n;netDefaultContext=&ctx;static const size_t readonly_length=SIZE_MAX;
 error_t e={fn}(NULL,(const uint8_t *)&netDefaultContext,SIZE_MAX,out,ignored_alias?(size_t *)&netDefaultContext:(size_t *)&readonly_length);calls++;
 assert(e==NO_ERROR && !memcmp(bytes,expected,16) && !memcmp(&ctx,&expected_context,sizeof ctx) && netDefaultContext==&ctx && readonly_length==SIZE_MAX);
}}
int main(void){{
 memset(&ctx,0x39,sizeof ctx);memcpy(&expected_context,&ctx,sizeof ctx);unsigned slots[]={{0,1,3}};
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned slot=0;slot<3;slot++)for(unsigned alias=0;alias<2;alias++)check(bits*65537U,bits,slots[slot],alias);
 const uint32_t edges[]={{0,1,INT32_MAX-1,INT32_MAX,2147483648u,2147483649u,UINT32_MAX-1,UINT32_MAX}};
 for(unsigned k=0;k<8;k++)for(unsigned slot=0;slot<3;slot++)for(unsigned alias=0;alias<2;alias++)check(edges[k],k,slots[slot],alias);
 for(uint32_t bits=0;bits<65536;bits++){{
  ctx.numInterfaces=bits*65537U;expected_context.numInterfaces=ctx.numInterfaces;netDefaultContext=&ctx;error_t e={fn}(NULL,NULL,0,(MibVariant *)(void *)&ctx.numInterfaces,(size_t *)&netDefaultContext);calls++;assert(e==NO_ERROR && !memcmp(&ctx,&expected_context,sizeof ctx) && netDefaultContext==&ctx);
 }}
 for(unsigned k=0;k<8;k++){{
  const NetContext readonly_context={{.numInterfaces=edges[k]}};netDefaultContext=(NetContext *)&readonly_context;MibVariant output;size_t unused;
  assert({fn}(NULL,NULL,SIZE_MAX,&output,&unused)==NO_ERROR && output.integer==oracle(edges[k]) && netDefaultContext==&readonly_context);calls++;
 }}
 union {{MibVariant value;size_t length;}} alias;
 for(unsigned k=0;k<8;k++){{
  alias.length=SIZE_MAX;unsigned char expected[sizeof alias];memcpy(expected,&alias,sizeof alias);int32_t value=oracle(edges[k]);memcpy(expected,&value,4);ctx.numInterfaces=edges[k];expected_context.numInterfaces=edges[k];netDefaultContext=&ctx;
  assert({fn}(NULL,NULL,SIZE_MAX,&alias.value,&alias.length)==NO_ERROR && !memcmp(expected,&alias,sizeof alias) && !memcmp(&ctx,&expected_context,sizeof ctx));calls++;
 }}
 int32_t exact;ctx.numInterfaces=2147483648u;netDefaultContext=&ctx;
 assert({fn}(NULL,NULL,0,(MibVariant *)(void *)&exact,NULL)==NO_ERROR && exact==INT32_MIN);calls++;
 assert(calls==458817UL);printf("actual_calls=%lu; signed conversion, packed output frames, count aliases, ignored private-global aliases, readonly context and exact member storage passed\\n",calls);
}}
''');jobs.append((fn,d,unit,control))
def task(job):
 fn,d,unit,control=job;extra={src,unit,control,pathlib.Path(__file__),proof/'config/net_config.h',profile/'config/net_config.h',run/'run-inputs.json'};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(src.read_text());a=[x.replace(str(profile/'config'),str(proof/'config')) for x in a];a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
 text=(d/'run.log').read_text();assert 'actual_calls=458817;' in text;v.write_json(d/'result.json',{'actual_calls':458817});print(fn,text,flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs))
v.write_json(w/'result.json',{'actual_calls':917634,'scope':'Actual getter and private static default-context storage in original C amalgamation. Arithmetic signed-conversion oracle;65536 fullwidth patterns, eight boundaries, packed offsets0/1/3, ignored readonly/global/length aliases, source-count alias, readonly contexts, exact int32 storage, complete frames. Finite native evidence.'})
