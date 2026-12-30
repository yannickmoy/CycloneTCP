"""Exercise actual decoder effects, including alias order and a separate cursor-wrap counterexample."""
import pathlib,json,sys,shlex,re,subprocess,argparse
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();w=args.out.resolve();w.mkdir();run=args.run.resolve();profile=run/'mqtt__mqtt_client_misc.c';source=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "mqtt/mqtt_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(MqttPacketHeader)==1 && sizeof(MqttPacketType)==4 && sizeof(MqttQosLevel)==4 && sizeof(bool_t)==4 && __BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Reviewed packed layout and scalar representations");
static void put(uint8_t *p,uint64_t x,unsigned width){for(unsigned j=0;j<width;j++){p[j]=(uint8_t)(x%256);x/=256;}}
static uint64_t get(const uint8_t *p,unsigned width){uint64_t x=0;for(unsigned j=width;j;j--)x=x*256+p[j-1];return x;}
static error_t simulate(uint8_t *memory,size_t start,size_t length,unsigned position,unsigned type,unsigned dup,unsigned qos,unsigned retain,unsigned remain){
 size_t n=get(memory+position,8),head=n;if(n+1>length)return ERROR_INVALID_LENGTH;
 put(memory+type,memory[start+head]/16,4);
 put(memory+dup,(memory[start+head]/8)%2,4);
 put(memory+qos,(memory[start+head]/2)%4,4);
 put(memory+retain,memory[start+head]%2,4);
 n++;put(memory+remain,0,8);
 uint64_t weight=1;
 for(unsigned i=0;i<4;i++){
  if(n+1>length)return ERROR_INVALID_LENGTH;
  n++;unsigned digit=memory[start+head+1+i];
  if(digit>=128 && i==3)return ERROR_INVALID_SYNTAX;
  put(memory+remain,get(memory+remain,8)|(uint64_t)(digit%128)*weight,8);
  if(digit<128){put(memory+position,n,8);return NO_ERROR;}
  weight*=128;
 }
 assert(0);return ERROR_FAILURE;
}
static error_t actual(uint8_t *memory,size_t start,size_t length,unsigned position,unsigned type,unsigned dup,unsigned qos,unsigned retain,unsigned remain){return mqttDeserializeHeader(memory+start,length,(size_t *)(memory+position),(MqttPacketType *)(memory+type),(bool_t *)(memory+dup),(MqttQosLevel *)(memory+qos),(bool_t *)(memory+retain),(size_t *)(memory+remain));}
int main(int argc,char **argv){
 if(argc>1){uint8_t *input=malloc(8);assert(input);memset(input,0,8);size_t pos=SIZE_MAX,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;error_t e=mqttDeserializeHeader(input,0,&pos,&type,&dup,&qos,&retain,&remaining);printf("unexpected_wrap_return=%d\n",e);free(input);return 0;}
 uint8_t *memory=malloc(96);assert(memory);uint8_t expected[96];unsigned long calls=0;
 size_t lengths[]={0,1,2,3,4,5,SIZE_MAX};
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned li=0;li<7;li++)for(unsigned offset=0;offset<2;offset++){
  for(unsigned j=0;j<96;j++)memory[j]=(uint8_t)(seed+37*j);
  memory[offset]=(uint8_t)(seed^(seed>>8));for(unsigned j=1;j<5;j++)memory[offset+j]=(uint8_t)((j&1)?seed:seed>>8);
  *(size_t *)(memory+64)=0;memcpy(expected,memory,96);
  error_t want=simulate(expected,offset,lengths[li],64,32,36,40,44,48);
  assert(actual(memory,offset,lengths[li],64,32,36,40,44,48)==want);calls++;assert(memcmp(memory,expected,96)==0);
 }
 // All offsets satisfy their scalar alignment. Input remains a byte view.
 const unsigned layouts[][7]={{0,64,16,16,16,16,24},{0,64,0,4,8,12,16},{8,64,8,8,8,8,8},{0,24,32,36,40,44,24},{0,0,32,36,40,44,48},{8,24,8,8,8,8,24},{1,64,0,4,8,12,16}};
 for(unsigned seed=0;seed<256;seed++)for(unsigned layout=0;layout<7;layout++)for(unsigned li=0;li<7;li++){
  for(unsigned j=0;j<96;j++)memory[j]=(uint8_t)(seed+37*j);
  const unsigned *o=layouts[layout];*(size_t *)(memory+o[1])=0;memcpy(expected,memory,96);
  error_t want=simulate(expected,o[0],lengths[li],o[1],o[2],o[3],o[4],o[5],o[6]);assert(actual(memory,o[0],lengths[li],o[1],o[2],o[3],o[4],o[5],o[6])==want);calls++;assert(memcmp(memory,expected,96)==0);
 }
 free(memory);
 // Exact short allocations suffice: no payload or unread length suffix is needed.
 for(unsigned flags=0;flags<256;flags++)for(unsigned width=1;width<=4;width++)for(unsigned overlong=0;overlong<2;overlong++){
  uint8_t *input=malloc(1+width);assert(input);input[0]=flags;uint64_t expectedRemaining=0,weight=1;
  for(unsigned j=0;j<width;j++){unsigned digit=overlong?0:127;input[1+j]=(uint8_t)(digit+(j+1<width?128:0));expectedRemaining+=digit*weight;weight*=128;}
  size_t pos=0,remaining;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
  assert(mqttDeserializeHeader(input,SIZE_MAX,&pos,&type,&dup,&qos,&retain,&remaining)==NO_ERROR);calls++;assert(pos==1+width && remaining==expectedRemaining);assert(type==(flags>>4) && dup==((flags>>3)&1) && qos==((flags>>1)&3) && retain==(flags&1));free(input);
 }
 for(uint64_t seed=0;seed<65536;seed++)for(unsigned part=0;part<3;part++){
  size_t n=part==0?seed:part==1?seed*UINT64_C(0x0001000100010001):SIZE_MAX-1-seed;if(n==SIZE_MAX)n=SIZE_MAX-1;const size_t pos=n;
  assert(mqttDeserializeHeader(NULL,0,(size_t *)&pos,NULL,NULL,NULL,NULL,NULL)==ERROR_INVALID_LENGTH);calls++;
 }
 static const size_t readonly=SIZE_MAX-1;assert(mqttDeserializeHeader(NULL,0,(size_t *)&readonly,NULL,NULL,NULL,NULL,NULL)==ERROR_INVALID_LENGTH);calls++;
 // A length error is not an output rollback, especially with a shared cursor/accumulator.
 uint8_t truncated[]={0x3D,0x81};size_t shared=0;MqttPacketType type;MqttQosLevel qos;bool_t dup,retain;
 assert(mqttDeserializeHeader(truncated,2,&shared,&type,&dup,&qos,&retain,&shared)==ERROR_INVALID_LENGTH);calls++;assert(shared==1 && type==3 && dup==1 && qos==2 && retain==1);
 uint8_t syntax[]={0x30,0x81,0x82,0x83,0xFF};size_t pos=0,remaining;
 assert(mqttDeserializeHeader(syntax,5,&pos,&type,&dup,&qos,&retain,&remaining)==ERROR_INVALID_SYNTAX);calls++;assert(pos==0 && remaining==(1UL+2UL*128+3UL*16384));
 assert(calls==1128707UL);printf("actual_calls=%lu; dynamic byte-store oracle, partial errors, legal aliases, short allocations and full-width early errors passed\n",calls);
}
''')
extra={pathlib.Path(__file__).resolve(),source,control,profile/'config/net_config.h',run/'run-inputs.json'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
a=shlex.split(source.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')]
try:
 v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');cmd=[str(w/'control'),'wrap'];v.write_json(w/'wrap.json',cmd);(w/'wrap.txt').write_text(shlex.join(cmd)+'\n')
 with (w/'wrap.log').open('w') as stream:ret=subprocess.run(cmd,cwd=r,stdout=stream,stderr=subprocess.STDOUT,timeout=30)
 log=(w/'wrap.log').read_text();assert ret.returncode!=0 and (('AddressSanitizer' in log and 'buffer-overflow' in log) or ('runtime error:' in log and ('offset' in log or 'pointer' in log)));v.write_json(w/'wrap-result.json',{'returncode':ret.returncode,'scope':'Direct-call cursor SIZE_MAX with bufferLen0 bypasses the n+1 comparison through unsigned wrap; sanitizer reports invalid pointer/heap access. No packet-path reachability claim.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(w/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Byte-level oracle re-reads mutated input after each output store and reproduces partial effects, including overlapping scalar outputs, accumulator/cursor alias and byte-view input aliases. Exact consumed-prefix allocations; noncanonical encodings accepted; fourth continuation error retains only three accumulated digits. Separate SIZE_MAX cursor overflow counterexample.'});print(text,flush=True)
