"""Exercise the Modbus exception getter including self-aliasing and error frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='modbusClientGetExceptionCode';profile=run/'modbus__modbus_client.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "modbus/modbus_client.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(ModbusExceptionCode)==4 && (ModbusExceptionCode)-1>0,"Reviewed uint32 exception-code domain");
int main(void) {
 ModbusClientContext context,before;struct {uint32_t left;ModbusExceptionCode value;uint32_t right;} output,expected;unsigned calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++) {
  memset(&context,low%256,sizeof context);memset(&output,(low+1)%256,sizeof output);uint32_t value=part==0?low:part==1?low<<16:UINT32_MAX-low;context.exceptionCode=value;memcpy(&before,&context,sizeof context);memcpy(&expected,&output,sizeof output);expected.value=value;
  assert(modbusClientGetExceptionCode(&context,&output.value)==NO_ERROR);calls++;assert(memcmp(&output,&expected,sizeof output)==0);assert(memcmp(&context,&before,sizeof context)==0);
  assert(modbusClientGetExceptionCode(&context,&context.exceptionCode)==NO_ERROR);calls++;assert(memcmp(&context,&before,sizeof context)==0);
  assert(modbusClientGetExceptionCode(NULL,&output.value)==ERROR_INVALID_PARAMETER);calls++;assert(memcmp(&output,&expected,sizeof output)==0);
  assert(modbusClientGetExceptionCode(&context,NULL)==ERROR_INVALID_PARAMETER);calls++;assert(memcmp(&context,&before,sizeof context)==0);
 }
 assert(modbusClientGetExceptionCode(NULL,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(modbusClientGetExceptionCode(&context+1,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(modbusClientGetExceptionCode(NULL,&output.value+1)==ERROR_INVALID_PARAMETER);calls++;
 assert(calls==786435);printf("actual_calls=%u; full-width copies, self-alias and complete context/output frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'modbus-exception-getter-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 exception-value partitions, 256 object-byte patterns, separate/self-alias success, NULL context/output errors and one-past unused companions. Complete context and guarded-output frames. ASan/UBSan.'});print(text)
