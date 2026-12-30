"""Native MIB-II IPv4 counter conversions and frames using original C and private state."""
import argparse,pathlib,json,sys,shlex,concurrent.futures
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';rows=json.load((proof/'selection.json').open());assert len(rows)==16;jobs=[]
for row in rows:
 fn,field,width=row['function'],row['field'],row['width'];d=w/fn;d.mkdir();unit=proof/fn/'original-unit.c';assert unit.exists();control=d/'control.c';count=393313+(65536 if width==32 else 0)
 text=f'''#include "{unit}"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(ctx_not_declared)==0,"unused");
static unsigned long calls;
static NetContext ctx,expected_context;
static uint32_t oracle(uint{width}_t n){{return (uint32_t)((uint64_t)n % UINT64_C(4294967296));}}
static void check(uint{width}_t n,unsigned seed,unsigned slot,unsigned ignored_alias){{
 union {{unsigned char bytes[16];MibVariant zero;struct __attribute__((packed)) {{unsigned char pad;MibVariant value;}} one;struct __attribute__((packed)) {{unsigned char pad[3];MibVariant value;}} three;}} storage;
 unsigned char *bytes=storage.bytes,expected[16];MibVariant *out=slot==0?&storage.zero:slot==1?&storage.one.value:&storage.three.value;assert((unsigned char *)(void *)out==bytes+slot);memset(bytes,seed,16);memcpy(expected,bytes,16);uint32_t value=oracle(n);memcpy(expected+slot,&value,4);ctx.ipv4SystemStats.{field}=n;expected_context.ipv4SystemStats.{field}=n;netDefaultContext=&ctx;static const size_t readonly_length=SIZE_MAX;
 error_t e={fn}(NULL,(const uint8_t *)&netDefaultContext,SIZE_MAX,out,ignored_alias?(size_t *)&netDefaultContext:(size_t *)&readonly_length);calls++;
 assert(e==NO_ERROR && !memcmp(bytes,expected,16) && !memcmp(&ctx,&expected_context,sizeof ctx) && netDefaultContext==&ctx && readonly_length==SIZE_MAX);
}}
int main(void){{
 memset(&ctx,0x39,sizeof ctx);memcpy(&expected_context,&ctx,sizeof ctx);unsigned slots[]={{0,1,3}};
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned slot=0;slot<3;slot++)for(unsigned alias=0;alias<2;alias++)check((uint{width}_t)(bits*UINT64_C(281479271743489)),bits,slots[slot],alias);
 const uint{width}_t edges[]={{0,1,INT32_MAX-1,INT32_MAX,(uint{width}_t)UINT64_C(2147483648),(uint{width}_t)UINT64_C(2147483649),UINT32_MAX-1,UINT32_MAX,(uint{width}_t)UINT64_C(4294967296),(uint{width}_t)UINT64_C(4294967297),UINT{width}_MAX-1,UINT{width}_MAX}};
 for(unsigned k=0;k<12;k++)for(unsigned slot=0;slot<3;slot++)for(unsigned alias=0;alias<2;alias++)check(edges[k],k,slots[slot],alias);
'''
 if width==32:text+=f''' for(uint32_t bits=0;bits<65536;bits++){{
  ctx.ipv4SystemStats.{field}=bits*65537U;expected_context.ipv4SystemStats.{field}=ctx.ipv4SystemStats.{field};netDefaultContext=&ctx;error_t e={fn}(NULL,NULL,0,(MibVariant *)(void *)&ctx.ipv4SystemStats.{field},(size_t *)&netDefaultContext);calls++;assert(e==NO_ERROR && !memcmp(&ctx,&expected_context,sizeof ctx) && netDefaultContext==&ctx);
 }}
'''
 text+=f''' for(unsigned k=0;k<12;k++){{
  const NetContext readonly_context={{.ipv4SystemStats.{field}=edges[k]}};netDefaultContext=(NetContext *)&readonly_context;MibVariant output;size_t unused;
  assert({fn}(NULL,NULL,SIZE_MAX,&output,&unused)==NO_ERROR && output.counter32==oracle(edges[k]) && netDefaultContext==&readonly_context);calls++;
 }}
 union {{MibVariant value;size_t length;}} alias;
 for(unsigned k=0;k<12;k++){{
  alias.length=SIZE_MAX;unsigned char expected[sizeof alias];memcpy(expected,&alias,sizeof alias);uint32_t value=oracle(edges[k]);memcpy(expected,&value,4);ctx.ipv4SystemStats.{field}=edges[k];expected_context.ipv4SystemStats.{field}=edges[k];netDefaultContext=&ctx;
  assert({fn}(NULL,NULL,SIZE_MAX,&alias.value,&alias.length)==NO_ERROR && !memcmp(expected,&alias,sizeof alias) && !memcmp(&ctx,&expected_context,sizeof ctx));calls++;
 }}
 uint32_t exact;ctx.ipv4SystemStats.{field}=UINT{width}_MAX;netDefaultContext=&ctx;
 assert({fn}(NULL,NULL,0,(MibVariant *)(void *)&exact,NULL)==NO_ERROR && exact==UINT32_MAX);calls++;
 assert(calls=={count}UL);printf("actual_calls=%lu; width{width} modulo conversion, packed outputs, readonly inputs, valid source aliases, ignored aliases, exact output member and full frames passed\\n",calls);
}}
''';text=text.replace('_Static_assert(sizeof(ctx_not_declared)==0,"unused");',f'_Static_assert(sizeof(((NetContext *)0)->ipv4SystemStats.{field})=={width//8} && sizeof(MibVariant)==8 && _Alignof(MibVariant)==1 && sizeof(size_t)==8,"Reviewed layout");');control.write_text(text);jobs.append((fn,d,unit,control,count))
def task(job):
 fn,d,unit,control,count=job;extra={src,unit,control,pathlib.Path(__file__),proof/'selection.json',proof/'config/net_config.h',profile/'config/net_config.h',run/'run-inputs.json'};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=[x.replace(str(profile/'config'),str(proof/'config')) for x in shlex.split(src.read_text())];a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
 assert f'actual_calls={count};' in (d/'run.log').read_text();v.write_json(d/'result.json',{'actual_calls':count});print(fn,count,flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs))
v.write_json(w/'result.json',{'actual_calls':sum(x[-1] for x in jobs),'scope':'Original getters and actual private default-context state;65536 fullwidth patterns,12 boundary inputs, modulo2^32 oracle, offsets0/1/3, readonly and partial inputs, same uint32 source/output storage for32-bit fields, ignored private-global/length aliases, exact uint32 output and complete frames. Finite native evidence.'})
