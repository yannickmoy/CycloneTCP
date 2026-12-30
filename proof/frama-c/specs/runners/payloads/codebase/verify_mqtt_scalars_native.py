"""Exercise actual MQTT scalar I/O and separately reproduce the excluded size_t wrap."""
import argparse,json,pathlib,shlex,subprocess,sys
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt__mqtt_client_misc.c';command=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "mqtt/mqtt_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8,"Reviewed size_t profile");
static unsigned calls;
static void check(unsigned width,size_t length,size_t start,unsigned input) {
 uint8_t bytes[8],expected[8];size_t pos=start;error_t result;
 for(unsigned k=0;k<8;k++)bytes[k]=expected[k]=(uint8_t)(31*k+7);
 int ok=start<=length && width<=length-start;
 if(ok){if(width==1)expected[start]=(uint8_t)input;else {expected[start]=(uint8_t)(input/256);expected[start+1]=(uint8_t)(input%256);}}
 result=width==1 ? mqttSerializeByte(bytes,length,&pos,(uint8_t)input) : mqttSerializeShort(bytes,length,&pos,(uint16_t)input);calls++;
 assert(result==(ok ? NO_ERROR : ERROR_BUFFER_OVERFLOW));assert(pos==(ok ? start+width : start));assert(memcmp(bytes,expected,8)==0);
 uint8_t byte=0xa5;uint16_t word=0xa55a;pos=start;
 result=width==1 ? mqttDeserializeByte(bytes,length,&pos,&byte) : mqttDeserializeShort(bytes,length,&pos,&word);calls++;
 assert(result==(ok ? NO_ERROR : ERROR_BUFFER_OVERFLOW));assert(pos==(ok ? start+width : start));assert(memcmp(bytes,expected,8)==0);
 if(ok)assert((width==1 ? (unsigned)byte : (unsigned)word)==(width==1 ? input%256 : input));
 else {assert(byte==0xa5);assert(word==0xa55a);}
}
int main(void) {
 const unsigned values[]={0,1,127,128,255,256,32767,32768,65535};
 for(unsigned width=1;width<=2;width++)for(size_t length=0;length<=8;length++)for(size_t start=0;start<=9;start++)for(unsigned k=0;k<9;k++)check(width,length,start,values[k]);
 for(unsigned width=1;width<=2;width++)for(unsigned value=0;value<=(width==1 ? 255U : 65535U);value++)for(size_t start=0;start<5;start++)check(width,8,start,value);
 for(unsigned width=1;width<=2;width++) {
  size_t pos=SIZE_MAX-width;
  error_t result=width==1 ? mqttSerializeByte(NULL,0,&pos,0) : mqttSerializeShort(NULL,0,&pos,0);calls++;
  assert(result==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX-width);
  result=width==1 ? mqttDeserializeByte(NULL,0,&pos,NULL) : mqttDeserializeShort(NULL,0,&pos,NULL);calls++;
  assert(result==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX-width);
 }
 uint8_t alias[2]={231,0};size_t pos=0;assert(mqttDeserializeByte(alias,1,&pos,alias+1)==NO_ERROR);calls++;assert(pos==1 && alias[0]==231 && alias[1]==231);
 assert(calls==661165);printf("calls=%u; full byte/short values, bounds, frames, null failures and byte alias passed\n",calls);
}
''')
overflow=out/'overflow.c';overflow.write_text(r'''
#include "mqtt/mqtt_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
int main(int argc,char **argv) {
 assert(argc==2);uint8_t buffer[8]={0},byte=0;uint16_t word=0;
 volatile size_t bad=SIZE_MAX;size_t pos=bad;error_t result;
 if(argv[1][0]=='0')result=mqttSerializeByte(buffer,0,&pos,7);
 else if(argv[1][0]=='1'){pos=bad-1;result=mqttSerializeShort(buffer,0,&pos,7);}
 else if(argv[1][0]=='2')result=mqttDeserializeByte(buffer,0,&pos,&byte);
 else {pos=bad-1;result=mqttDeserializeShort(buffer,0,&pos,&word);}
 printf("unexpected return=%d position=%zu\n",result,pos);return 0;
}
''')
extra={command,control,overflow,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
def compile_file(source,name,sanitizers):
 a=shlex.split(command.read_text());a.remove('-fsyntax-only');a[-1]=str(source);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize='+sanitizers,'-fno-sanitize-recover=all','-fno-omit-frame-pointer','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/name)];v.command_run(a,out,'compile-'+name)
compile_file(control,'control','undefined');v.command_run([str(out/'control')],out,'run');compile_file(overflow,'overflow','address,undefined');findings=[]
for k,fn in enumerate(['mqttSerializeByte','mqttSerializeShort','mqttDeserializeByte','mqttDeserializeShort']):
 a=[str(out/'overflow'),str(k)];v.write_json(out/(fn+'-command.json'),a);res=subprocess.run(a,cwd=r,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);(out/(fn+'.log')).write_text(res.stdout);assert res.returncode!=0 and ('stack-buffer-overflow' in res.stdout or 'stack-buffer-underflow' in res.stdout or 'runtime error:' in res.stdout),(fn,res.returncode,res.stdout);findings.append({'function':fn,'position':2**64-(1 if k%2==0 else 2),'buffer_length':0,'exit_code':res.returncode,'actual_body_executed':True})
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'ordinary_calls':661165,'overflow_controls':findings,'scope':'Local actual-body tests; position overflow is deliberately outside the candidate nonwrapping contract. No claim that protocol callers can supply these positions, and no C repair applied.'});assert before==after;print((out/'run.log').read_text());print('All four actual-body overflow controls failed under sanitizers as expected.')
