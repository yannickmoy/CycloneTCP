"""Validate actual peer-address aggregate copies, self-copy and guarded unused arguments."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'peer-addresses-contexts.json').open()):
 file,fn,ty,addr,port=t['file'],t['fn'],t['type'],t['address'],t['port'];work=out/fn;work.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=work/'control.c'
 code=r'''#include "@FILE@"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && sizeof(IpAddr)==24 && sizeof(size_t)==8,"Reviewed dual-stack layout");
static void check(@TYPE@ *context,const IpAddr *source,uint16_t value){
 @TYPE@ old;IpAddr expected;memcpy(&old,context,sizeof old);memcpy(&expected,source,sizeof expected);
 assert(@FN@(context,source,value)==NO_ERROR);
 assert(context->@ADDR@.length==expected.length);assert(memcmp(context->@ADDR@.ipv6Addr.b,expected.ipv6Addr.b,16)==0);assert(context->@PORT@==value);
 for(size_t j=0;j<sizeof *context;j++){size_t a=offsetof(@TYPE@,@ADDR@),p=offsetof(@TYPE@,@PORT@);if((j>=a && j<a+sizeof(IpAddr)) || (j>=p && j<p+sizeof(uint16_t)))continue;assert(((unsigned char *)context)[j]==((unsigned char *)&old)[j]);}
}
int main(void){
 unsigned long calls=0;@TYPE@ context;IpAddr source,saved;
 const size_t high[]={0,((size_t)1)<<32,SIZE_MAX^((size_t)65535)};
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned partition=0;partition<3;partition++)for(unsigned self=0;self<2;self++){
  memset(&context,(seed+partition)%256,sizeof context);memset(&source,(seed+13)%256,sizeof source);
  source.length=high[partition]|seed;for(unsigned j=0;j<16;j++)source.ipv6Addr.b[j]=(uint8_t)((seed>>(j%2?8:0))+37*j+partition);
  @STATE_SETUP@
  if(self)memcpy(&context.@ADDR@,&source,sizeof source);memcpy(&saved,&source,sizeof source);
  check(&context,self?&context.@ADDR@:&source,(uint16_t)seed);calls++;
  check(&context,&context.@ADDR@,(uint16_t)(65535-seed));calls++;
  assert(memcmp(&source,&saved,sizeof source)==0);
 }
 IpAddr unwritten;@TYPE@ unused;
 assert(@FN@(NULL,NULL,0)==ERROR_INVALID_PARAMETER);calls++;
 assert(@FN@(NULL,&unwritten,65535)==ERROR_INVALID_PARAMETER);calls++;
 assert(@FN@(NULL,&unwritten+1,0)==ERROR_INVALID_PARAMETER);calls++;
 assert(@FN@(&unused,NULL,0)==ERROR_INVALID_PARAMETER);calls++;
 assert(@FN@(&unused+1,NULL,0)==ERROR_INVALID_PARAMETER);calls++;
 static const @TYPE@ readonlyContext={@CONST_STATE@};
 assert(@FN@((@TYPE@ *)&readonlyContext,NULL,0)==ERROR_INVALID_PARAMETER);calls++;
 static const IpAddr readonlySource={.length=SIZE_MAX,.ipv6Addr={.b={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15}}};
 memset(&context,0,sizeof context);check(&context,&readonlySource,65535);calls++;
 @WRONG_STATE@
 assert(calls==@CALLS@UL);printf("actual_calls=%lu; full port range, address patterns/size_t partitions, disjoint/self copy, exact values and outside-write frames passed\n",calls);
}
'''
 wrong=r'''const uint32_t highState[]={0,UINT32_C(0x80000000),UINT32_C(0xffff0000)};
 for(unsigned partition=0;partition<3;partition++)for(uint32_t low=0;low<65536;low++){
  uint32_t state=highState[partition]|low;if(state==0)continue;memset(&context,(low+1)%256,sizeof context);context.state=(TftpClientState)state;@TYPE@ before;memcpy(&before,&context,sizeof before);
  assert(@FN@(&context,&unwritten+1,65535)==ERROR_WRONG_STATE);calls++;assert(memcmp(&context,&before,sizeof context)==0);
 }
 assert(@FN@((@TYPE@ *)&readonlyContext,&unwritten+1,65535)==ERROR_WRONG_STATE);calls++;
'''
 count=786439+(196608 if t['state'] else 0)
 code=code.replace('@WRONG_STATE@',wrong if t['state'] else '').replace('@STATE_SETUP@','context.state=TFTP_CLIENT_STATE_CLOSED;' if t['state'] else '').replace('@CONST_STATE@','.state=(TftpClientState)1' if t['state'] else '0')
 for key,value in {'FILE':file,'TYPE':ty,'FN':fn,'ADDR':addr,'PORT':port,'CALLS':str(count)}.items():code=code.replace('@'+key+'@',value)
 control.write_text(code);extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')]
 try:v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after
 result={'function':fn,'inputs_unchanged':True,'actual_calls':count,'scope':'Every uint16 port over three size_t high partitions and disjoint/exact-self source, with repeated self-copy and complemented port (786432 calls), five unused-argument combinations, actual read-only NULL-source context and actual read-only address (7). TFTP additionally tests 196607 nonzero uint32 state patterns with one-past source and one actual read-only wrong-state context. Exact length/all sixteen address bytes and complete context frame outside aggregate address/port writes; separate source preserved. Padding inside aggregate write is unconstrained. ASan/UBSan.'};v.write_json(work/'result.json',result);results.append(result);print((work/'run.log').read_text(),flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results)})
