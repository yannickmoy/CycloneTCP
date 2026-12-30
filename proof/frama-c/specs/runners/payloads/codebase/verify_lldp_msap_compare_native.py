"""Check actual LLDP MSAP comparison against a bytewise oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'lldp__lldp_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "lldp/lldp_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && FALSE==0 && TRUE==1,"Reviewed size and Boolean domains");
static bool_t same(const LldpMsapId *a,const LldpMsapId *b){if(a->chassisIdLen!=b->chassisIdLen)return FALSE;for(size_t j=0;j<a->chassisIdLen;j++)if(a->chassisId[j]!=b->chassisId[j])return FALSE;if(a->portIdLen!=b->portIdLen)return FALSE;for(size_t j=0;j<a->portIdLen;j++)if(a->portId[j]!=b->portId[j])return FALSE;return TRUE;}
int main(void){
 unsigned long calls=0;uint8_t c1[96],c2[96],p1[96],p2[96],savedC1[96],savedC2[96],savedP1[96],savedP2[96];
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned li=0;li<4;li++)for(unsigned mode=0;mode<8;mode++){
  size_t lengths[]={0,1,7,32},offsets[]={0,1,31};size_t n=lengths[li],offset=n?offsets[seed%3]:96;
  for(unsigned j=0;j<96;j++){c1[j]=(uint8_t)((j&1)?(seed>>8)+j/2:seed+j/2);p1[j]=(uint8_t)((j&1)?seed+j/2:(seed>>8)+j/2);}
  memcpy(c2,c1,sizeof c1);memcpy(p2,p1,sizeof p1);LldpMsapId a,b,oldA,oldB;memset(&a,seed%256,sizeof a);memset(&b,seed/256,sizeof b);a.chassisId=c1+offset;b.chassisId=c2+offset;a.chassisIdLen=n;b.chassisIdLen=n;a.portId=p1+offset;b.portId=p2+offset;a.portIdLen=n;b.portIdLen=n;
  if(mode==1)b.chassisIdLen=n+1;
  if(mode==2 && n)c2[offset+n/2]^=1;
  if(mode==3)b.portIdLen=n+1;
  if(mode==4 && n)p2[offset+n/2]^=1;
  if(mode==6){b.chassisId=a.chassisId;b.portId=n?p1+offset+1:p1+96;}
  if(mode==7){a.chassisIdLen=8;b.chassisIdLen=8;a.chassisId=(const uint8_t *)&a.chassisIdLen;b.chassisId=(const uint8_t *)&b.chassisIdLen;}
  const LldpMsapId *right=mode==5?&a:&b;bool_t expected=same(&a,right);memcpy(&oldA,&a,sizeof a);memcpy(&oldB,&b,sizeof b);memcpy(savedC1,c1,96);memcpy(savedC2,c2,96);memcpy(savedP1,p1,96);memcpy(savedP2,p2,96);
  assert(lldpCompareMsapId(&a,right)==expected);calls++;assert(memcmp(&a,&oldA,sizeof a)==0);assert(memcmp(&b,&oldB,sizeof b)==0);assert(memcmp(c1,savedC1,96)==0);assert(memcmp(c2,savedC2,96)==0);assert(memcmp(p1,savedP1,96)==0);assert(memcmp(p2,savedP2,96)==0);
 }
 for(unsigned part=0;part<3;part++)for(uint64_t seed=0;seed<65536;seed++){
  size_t value=part==0?(size_t)seed:part==1?(size_t)(seed*UINT64_C(0x0001000100010001)):SIZE_MAX-(size_t)seed;if(value==0)value=1;LldpMsapId a,b;
  a.chassisIdLen=0;b.chassisIdLen=value;assert(lldpCompareMsapId(&a,&b)==FALSE);calls++;
  a.chassisIdLen=value;b.chassisIdLen=0;assert(lldpCompareMsapId(&a,&b)==FALSE);calls++;
  a.chassisIdLen=0;b.chassisIdLen=0;a.chassisId=c1+96;b.chassisId=c2+96;a.portIdLen=0;b.portIdLen=value;assert(lldpCompareMsapId(&a,&b)==FALSE);calls++;
  a.portIdLen=value;b.portIdLen=0;assert(lldpCompareMsapId(&a,&b)==FALSE);calls++;
 }
 static const uint8_t chassis[2]={0,255},port[2]={255,0};static const LldpMsapId readonlyA={.chassisId=chassis,.chassisIdLen=2,.portId=port,.portIdLen=2},readonlyB={.chassisId=chassis,.chassisIdLen=2,.portId=port,.portIdLen=2};
 assert(lldpCompareMsapId(&readonlyA,&readonlyB)==TRUE);calls++;assert(lldpCompareMsapId(&readonlyA,&readonlyA)==TRUE);calls++;
 LldpMsapId first,second;const uint8_t x[1]={'a'},y[1]={'b'};first.chassisId=x;second.chassisId=y;first.chassisIdLen=1;second.chassisIdLen=1;assert(lldpCompareMsapId(&first,&second)==FALSE);calls++;assert(lldpCompareMsapId(&second,&first)==FALSE);calls++;
 assert(calls==2883588UL);printf("actual_calls=%lu; bytewise comparison oracle, full-width mismatch partitions, zero/alias/metadata payloads and complete byte frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':2883588,'scope':'Actual lldpCompareMsapId body; bytewise equality oracle, every uint16 octet-pattern seed across four lengths and eight cases, self/overlapping/metadata payload aliases, three full-width size_t partitions on four no-payload-access mismatch paths, complete metadata/payload byte frames and actual read-only inputs. Reached zero-length memcmp calls use non-NULL one-past pointers.'});print((out/'run.log').read_text())
