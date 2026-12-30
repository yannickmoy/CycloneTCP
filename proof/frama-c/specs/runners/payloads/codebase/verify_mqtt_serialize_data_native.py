"""Exercise actual MQTT raw-data serialization against a byte-copy/position-overlay oracle."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mqtt__mqtt_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "mqtt/mqtt_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && __BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Reviewed uint64 little-endian sizes");
static void encode(uint8_t *b,size_t value){for(unsigned j=0;j<8;j++)b[j]=(uint8_t)(value>>(8*j));}
int main(int argc,char **argv) {
 if(argc>1) {
  unsigned length=argv[1][4]=='1'?1:2;uint8_t *buffer=malloc(16);uint8_t data[2]={0xA5,0x5A};assert(buffer);size_t pos=SIZE_MAX-(length-1);
  error_t error=mqttSerializeData(buffer,0,&pos,data,length);printf("unexpected_wrap_return=%d\n",error);free(buffer);return 0;
 }
 struct {uint8_t before[8],buffer[64],after[8];} output,expected;uint8_t data[96],savedData[96];unsigned long calls=0;
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned pi=0;pi<3;pi++)for(unsigned li=0;li<5;li++)for(unsigned ci=0;ci<6;ci++) {
  size_t positions[]={0,3,16},lengths[]={0,1,2,8,32};size_t n=positions[pi],length=lengths[li],sum=n+length;size_t capacities[]={0,n,sum?sum-1:0,sum,sum+1,SIZE_MAX};size_t capacity=capacities[ci],pos=n;
  memset(&output,seed%256,sizeof output);for(unsigned j=0;j<96;j++)data[j]=(uint8_t)((j&1)?(seed>>8)+j/2:seed+j/2);memcpy(savedData,data,sizeof data);memcpy(&expected,&output,sizeof output);
  const uint8_t *source=length==0 && (seed&1)?data+96:data;unsigned ok=sum<=capacity;
  if(ok)for(size_t j=0;j<length;j++)expected.buffer[n+j]=source[j];
  assert(mqttSerializeData(output.buffer,capacity,&pos,source,length)==(ok?NO_ERROR:ERROR_BUFFER_OVERFLOW));calls++;assert(pos==(ok?sum:n));assert(memcmp(&output,&expected,sizeof output)==0);assert(memcmp(data,savedData,sizeof data)==0);
 }
 for(unsigned part=0;part<3;part++)for(uint64_t seed=0;seed<65536;seed++) {
  size_t value=part==0?(size_t)seed:part==1?(size_t)(seed*UINT64_C(0x0001000100010001)):SIZE_MAX-(size_t)seed;if(value==0)value=1;
  size_t pos=value;assert(mqttSerializeData(NULL,0,&pos,NULL,0)==ERROR_BUFFER_OVERFLOW && pos==value);calls++;
  pos=0;assert(mqttSerializeData(NULL,0,&pos,NULL,value)==ERROR_BUFFER_OVERFLOW && pos==0);calls++;
 }
 uint8_t *aliasBuffer=malloc(96);assert(aliasBuffer);uint8_t aliasExpected[96];
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned pi=0;pi<4;pi++)for(unsigned li=0;li<6;li++)for(unsigned ci=0;ci<3;ci++) {
  size_t positions[]={0,8,24,32},lengths[]={0,1,8,16,32,64};size_t n=positions[pi],length=lengths[li],sum=n+length,capacity=ci==0?0:ci==1?sum:SIZE_MAX;
  memset(aliasBuffer,pattern,96);for(unsigned j=0;j<96;j++)data[j]=(uint8_t)(pattern+j);size_t *pos=(size_t *)(aliasBuffer+32);*pos=n;memcpy(aliasExpected,aliasBuffer,96);unsigned ok=sum<=capacity;
  if(ok){for(size_t j=0;j<length;j++)aliasExpected[n+j]=data[j];encode(aliasExpected+32,sum);}
  assert(mqttSerializeData(aliasBuffer,capacity,pos,data,length)==(ok?NO_ERROR:ERROR_BUFFER_OVERFLOW));calls++;assert(*pos==(ok?sum:n));assert(memcmp(aliasBuffer,aliasExpected,96)==0);
 }
 free(aliasBuffer);
 for(unsigned pattern=0;pattern<256;pattern++)for(size_t n=0;n<=8;n++)for(size_t length=0;length<=8;length++)for(unsigned mode=0;mode<2;mode++) {
  size_t pos=n,sum=n+length,capacity=mode?sum:(sum?sum-1:0);uint8_t oldPosition[8];encode(oldPosition,n);memset(&output,pattern,sizeof output);memcpy(&expected,&output,sizeof output);unsigned ok=sum<=capacity;
  if(ok)for(size_t j=0;j<length;j++)expected.buffer[n+j]=oldPosition[j];
  assert(mqttSerializeData(output.buffer,capacity,&pos,&pos,length)==(ok?NO_ERROR:ERROR_BUFFER_OVERFLOW));calls++;assert(pos==(ok?sum:n));assert(memcmp(&output,&expected,sizeof output)==0);
 }
 for(uint32_t seed=0;seed<65536;seed++) {
  for(unsigned j=0;j<64;j++)output.buffer[j]=(uint8_t)((j&1)?(seed>>8)+j/2:seed+j/2);memcpy(&expected,&output,sizeof output);for(unsigned j=0;j<32;j++)expected.buffer[32+j]=output.buffer[j];size_t pos=32;
  assert(mqttSerializeData(output.buffer,64,&pos,output.buffer,32)==NO_ERROR && pos==64);calls++;assert(memcmp(&output,&expected,sizeof output)==0);
 }
 size_t pos=64;assert(mqttSerializeData(output.buffer,64,&pos,data+96,0)==NO_ERROR && pos==64);calls++;
 static const size_t readonly=SIZE_MAX;assert(mqttSerializeData(NULL,0,(size_t *)&readonly,NULL,0)==ERROR_BUFFER_OVERFLOW && readonly==SIZE_MAX);calls++;
 assert(calls==6416898UL);printf("actual_calls=%lu; payload/position overlay oracle, full-width errors, aliasing and byte frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'mqtt-serialize-data-contexts.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 negatives=[]
 for mode in ['wrap1','wrap2']:
  cmd=[str(out/'control'),mode];v.write_json(out/(mode+'.json'),cmd)
  with (out/(mode+'.log')).open('w') as stream:result=subprocess.run(cmd,cwd=r,stdout=stream,stderr=subprocess.STDOUT,timeout=30)
  log=(out/(mode+'.log')).read_text();assert result.returncode!=0 and (('AddressSanitizer' in log and 'buffer-overflow' in log) or ('runtime error:' in log and ('offset' in log or 'pointer' in log)))
  negatives.append({'mode':mode,'returncode':result.returncode,'scope':'Outside destination-validity precondition: position near SIZE_MAX plus one/two bytes wraps to zero and bypasses capacity test; expected sanitizer failure. No network reachability claim.'})
 v.write_json(out/'negative-controls.json',negatives)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==6416898;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Every uint16 seed supplies octet pairs, three finite positions, five lengths and six capacity patterns including SIZE_MAX; complete guarded output/source/position frames. Three full-width size_t partitions on no-access error paths; malloc-backed position metadata inside destination, input aliasing position metadata, disjoint slices in one buffer, one-past zero-copy and read-only error metadata. Bytewise copy plus position-overlay oracle. ASan/UBSan; two separately classified outside-precondition wrap probes.'});print(text)
