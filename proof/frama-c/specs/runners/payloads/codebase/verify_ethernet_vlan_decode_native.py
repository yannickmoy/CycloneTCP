"""Check actual VLAN decoding and ordered overlapping stores against a byte oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ethernet_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(VlanTag)==4 && _Alignof(VlanTag)==1 && sizeof(size_t)==8,"Reviewed packed VLAN layout and size_t width");
typedef union { VlanTag tag;uint16_t words[16];uint8_t bytes[32]; } Storage;
typedef struct { uint64_t before[2];uint16_t vid,protocol;uint64_t after[2]; } Outputs;
static Storage object,expected;static Outputs outputs,wanted;static uint8_t frame[32],frame_before[32];
static unsigned long regular,shorts,readonly_calls,aliases,partial,helpers,changed_second_read;
static uint16_t be16(const uint8_t *p){return 256U*p[0]+p[1];}
static void check(unsigned sample,unsigned k){
 memset(frame,sample&255,sizeof frame);frame[0]=sample/256;frame[1]=sample%256;frame[2]=(sample+k)/256;frame[3]=(sample+k)%256;memcpy(frame_before,frame,sizeof frame);
 memset(&outputs,k,sizeof outputs);memcpy(&wanted,&outputs,sizeof outputs);wanted.vid=be16(frame)%4096;wanted.protocol=be16(frame+2);
 const size_t lengths[]={4,5,32,SIZE_MAX};assert(ethDecodeVlanTag(frame,lengths[k],&outputs.vid,&outputs.protocol)==NO_ERROR);assert(!memcmp(&outputs,&wanted,sizeof outputs));assert(!memcmp(frame,frame_before,sizeof frame));regular++;
}
static void overlap(unsigned sample,unsigned alignment,unsigned which){
 memset(&object,sample&255,sizeof object);for(unsigned i=0;i<4;i++)object.bytes[alignment+i]=(uint8_t)(sample/(i%2?1:256)+17*i);memcpy(&expected,&object,sizeof object);
 const unsigned positions[4][2]={{8,8},{0,1},{1,0},{1,1}};unsigned vi=positions[which][0],ti=positions[which][1];uint16_t old_type=be16(expected.bytes+alignment+2);uint16_t id=be16(expected.bytes+alignment)%4096;memcpy(expected.bytes+2*vi,&id,2);uint16_t type=be16(expected.bytes+alignment+2);changed_second_read+=old_type!=type;memcpy(expected.bytes+2*ti,&type,2);
 assert(ethDecodeVlanTag(object.bytes+alignment,SIZE_MAX,&object.words[vi],&object.words[ti])==NO_ERROR);assert(!memcmp(&object,&expected,sizeof object));aliases++;
}
static const uint8_t readonly_frame[4]={0xab,0xcd,0x86,0xdd};
int main(void){
 for(unsigned sample=0;sample<65536;sample++){
  for(unsigned k=0;k<4;k++)check(sample,k);
  for(size_t n=0;n<4;n++){assert(ethDecodeVlanTag(NULL,n,NULL,NULL)==ERROR_INVALID_LENGTH);shorts++;}
  uint16_t id,type;assert(ethDecodeVlanTag(readonly_frame,SIZE_MAX,&id,&type)==NO_ERROR);assert(id==0xbcd && type==0x86dd);readonly_calls++;
  for(unsigned alignment=0;alignment<4;alignment++)for(unsigned k=0;k<4;k++)overlap(sample,alignment,k);
  assert(swapInt16((uint16_t)sample)==(uint16_t)((sample%256)*256+sample/256));helpers++;
 }
 uint8_t partial_frame[64];partial_frame[0]=0xfa;partial_frame[1]=0xbc;partial_frame[2]=0x12;partial_frame[3]=0x34;uint16_t id,type;assert(ethDecodeVlanTag(partial_frame,SIZE_MAX,&id,&type)==NO_ERROR);assert(id==0xabc && type==0x1234);partial++;
 printf("regular=%lu; short=%lu; readonly=%lu; aliases=%lu; partial=%lu; helpers=%lu; changed_second_read=%lu; actual decoder and byte-swap helper, independent ordered byte oracle, all 16-bit field samples, full size_t endpoints, packed-frame alignments, same/overlapping outputs, partial fields and whole-object frames passed\n",regular,shorts,readonly_calls,aliases,partial,helpers,changed_second_read);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ethernet_misc.c',str(r.parent/'Common/cpu_endian.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|short|readonly|aliases|partial|helpers|changed_second_read)=(\d+);',s)};assert len(counts)==7 and counts['changed_second_read']>0;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
