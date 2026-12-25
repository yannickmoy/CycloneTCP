"""Check enabled window-scale computation against an integer threshold oracle."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__tcp_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "core/tcp_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if TCP_WINDOW_SCALE_SUPPORT != ENABLED
#error Check actual enabled body
#endif
_Static_assert(sizeof(size_t)==8,"Reviewed size_t profile");
static unsigned calls;
static void check(size_t capacity,unsigned pattern) {
 Socket socket,expected;
 memset(&socket,pattern,sizeof socket);socket.rxBufferSize=capacity;
 memcpy(&expected,&socket,sizeof socket);
 uint64_t window=(uint32_t)capacity;unsigned shift=0;
 for(unsigned k=16;k<32;k++)shift+=(window >= (UINT64_C(1)<<k));
 expected.rcvWndShift=shift;
 tcpComputeWindowScaleFactor(&socket);calls++;
 assert(memcmp(&socket,&expected,sizeof socket)==0);
 assert(((uint32_t)capacity >> socket.rcvWndShift)<=UINT16_MAX);
 assert(socket.rcvWndShift==0 || ((uint32_t)capacity >> (socket.rcvWndShift-1))>UINT16_MAX);
}
int main(void) {
 const size_t high[]={0,UINT64_C(1)<<32,SIZE_MAX-UINT32_MAX};
 for(unsigned lo=0;lo<=65535;lo++)for(unsigned h=0;h<3;h++) {
  check(high[h]+lo,lo%256);
  check(high[h]+((uint32_t)lo<<16)+65535,lo%256);
 }
 for(unsigned k=16;k<32;k++)for(int delta=-2;delta<=2;delta++)for(unsigned h=0;h<3;h++)
  check(high[h]+(UINT64_C(1)<<k)+delta,k);
 assert(calls==393456);
 printf("calls=%u; threshold oracle, all 16-bit partitions, three upper size_t parts and complete Socket frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':393456,'scope':'Actual enabled body, independent count-of-thresholds oracle, finite boundary/domain partitions with full Socket object comparison.'});print((out/'run.log').read_text())
