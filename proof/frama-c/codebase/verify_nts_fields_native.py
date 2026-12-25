"""Check actual Client field functions with full object-frame sanitizer controls."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();work=args.out.resolve();work.mkdir();results=[]
for item in json.load((b/'nts-fields-contexts.json').open()):
 fn,kind=item['fn'],item['kind'];out=work/fn;out.mkdir();profile=run/item['file'].replace('/','__');native=profile/'native-command.txt';control=out/'control.c'
 prefix='#include "'+item['file']+'"\n#include <assert.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <string.h>\n'
 if kind=='callback':body='static unsigned callbackCalls;\nstatic error_t cbA(@PARAMS@){@UNUSED@ callbackCalls++;return NO_ERROR;}\nstatic error_t cbB(@PARAMS@){@UNUSED@ callbackCalls++;return ERROR_FAILURE;}\nint main(void) {\n NtsClientContext context,expected;unsigned calls=0;\n @TYPE@ choices[]={NULL,cbA,cbB};\n for(unsigned pattern=0;pattern<256;pattern++)for(unsigned choice=0;choice<3;choice++) {\n  memset(&context,pattern,sizeof context);memcpy(&expected,&context,sizeof context);expected.@FIELD@=choices[choice];\n  error_t result=@FN@(&context,choices[choice]);calls++;assert(result==NO_ERROR);\n  result=@FN@(NULL,choices[choice]);calls++;assert(result==ERROR_INVALID_PARAMETER);\n  assert(memcmp(&context,&expected,sizeof context)==0);assert(callbackCalls==0);\n }\n assert(calls==1536);printf("calls=%u; callback storage, no invocation and full frames passed\\n",calls);\n}\n'
 elif kind=='interface':body=r'''int main(void) {
 @CONTEXT@ context,expected;NetInterface interfaces[2],before[2];unsigned calls=0;
 NetInterface *choices[]={NULL,interfaces,interfaces+1,interfaces+2};
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned choice=0;choice<4;choice++) {
  memset(&context,pattern,sizeof context);memset(interfaces,pattern+1,sizeof interfaces);
  memcpy(&expected,&context,sizeof context);memcpy(before,interfaces,sizeof interfaces);expected.interface=choices[choice];
  error_t result=@FN@(&context,choices[choice]);calls++;assert(result==NO_ERROR);
  assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(interfaces,before,sizeof interfaces)==0);
  result=@FN@(NULL,choices[choice]);calls++;assert(result==ERROR_INVALID_PARAMETER);
  assert(memcmp(&context,&expected,sizeof context)==0);assert(memcmp(interfaces,before,sizeof interfaces)==0);
 }
 assert(calls==2048);printf("calls=%u; NULL/live/one-past interface storage and full object frames passed\n",calls);
}
'''
 else:
  if kind=='timeout':op=r'''expected.timeout=value;
  error_t result=@FN@(&context,value);calls++;assert(result==NO_ERROR);
  result=@FN@(NULL,value);calls++;assert(result==ERROR_INVALID_PARAMETER);'''
  else:op=r'''context.kissCode=value;expected.kissCode=value;
  uint32_t result=@FN@(&context);calls++;assert(result==value);
  result=@FN@(NULL);calls++;assert(result==0);'''
  body=r'''int main(void) {
 @CONTEXT@ context,expected;unsigned calls=0;const uint32_t high[]={0,65536,UINT32_MAX-65535};
 for(unsigned part=0;part<3;part++)for(unsigned low=0;low<65536;low++) {
  uint32_t value=high[part]+low;memset(&context,low%256,sizeof context);memcpy(&expected,&context,sizeof context);
  @OP@
  assert(memcmp(&context,&expected,sizeof context)==0);
 }
 assert(calls==393216);printf("calls=%u; three uint32 partitions, NULL companions and full context frames passed\n",calls);
}
'''.replace('@OP@',op)
 control.write_text(prefix+body.replace('@PARAMS@',item.get('params','')).replace('@UNUSED@',item.get('unused','')).replace('@TYPE@',item.get('type','')).replace('@FIELD@',item.get('field','')).replace('@FN@',fn).replace('@CONTEXT@',item['context']))
 extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
 try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
 assert before==after
 result={'function':fn,'inputs_unchanged':True,'actual_calls':1536 if kind=='callback' else 2048 if kind=='interface' else 393216,'scope':'Actual body and full context frames; opaque interface pointers, callback stores with no invocation, or unsigned scalar partitions; paired NULL contexts.'};v.write_json(out/'result.json',result);results.append(result);print(fn,(out/'run.log').read_text(),flush=True)
v.write_json(work/'summary.json',{'results':results,'actual_calls':sum(x['actual_calls'] for x in results)})
