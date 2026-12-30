"""Exercise original multicast-entry deletion and actual unspecified-address constant."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__socket_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/socket_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(SOCKET_MAX_MULTICAST_SOURCES==PROOF_SOURCE_CAPACITY,"Requested source capacity is active");
_Static_assert(sizeof(size_t)==8 && sizeof(IpAddr)==24,"Reviewed dual-stack native layout");
int main(void){
 struct Entry {uint64_t left;SocketMulticastGroup group;uint64_t right;} entries[3],expected[3];unsigned long calls=0;
 unsigned char zeros[sizeof(IpAddr)]={0};assert(memcmp(&IP_ADDR_UNSPECIFIED,zeros,sizeof zeros)==0);
 for(unsigned high=0;high<3;high++)for(unsigned low=0;low<65536;low++)for(unsigned slot=0;slot<3;slot++){
  memset(entries,low%256,sizeof entries);entries[slot].group.addr.length=(size_t)low | (high==1 ? (size_t)1<<32 : high==2 ? (SIZE_MAX & ~(size_t)65535) : 0);
#if SOCKET_MAX_MULTICAST_SOURCES > 0
  entries[slot].group.numSources=((uint_t)low<<16)|low;
#endif
  memcpy(expected,entries,sizeof entries);memset(&expected[slot].group.addr,0,sizeof(IpAddr));
  for(unsigned repetition=0;repetition<2;repetition++){
   socketDeleteMulticastGroupEntry(&entries[slot].group);calls++;
   assert(entries[slot].group.addr.length==0);assert(memcmp(entries,expected,sizeof entries)==0);
  }
 }
 SocketMulticastGroup unwritten;socketDeleteMulticastGroupEntry(&unwritten);calls++;assert(unwritten.addr.length==0);assert(memcmp(&unwritten.addr,zeros,sizeof zeros)==0);
 assert(calls==1179649UL);printf("actual_calls=%lu; source_capacity=%u; full address zero-copy bytes in compiled layout, full array frames, uninitialized destination passed\n",calls,(unsigned)SOCKET_MAX_MULTICAST_SOURCES);
}
''')
zero=out/'zero-config';zero.mkdir();zero_header=zero/'net_config.h';zero_header.write_text('#include \"'+str(profile/'config/net_config.h')+'\"\n#undef SOCKET_MAX_MULTICAST_SOURCES\n#define SOCKET_MAX_MULTICAST_SOURCES 0\n');helper=r/'core/ip.c';extra={zero_header,native,control,helper,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);results=[]
try:
 for label,flags in [('default-four',['-DPROOF_SOURCE_CAPACITY=4']),('zero-sources',['-I'+str(zero),'-DPROOF_SOURCE_CAPACITY=0'])]:
  work=out/label;work.mkdir();a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[1:1]=flags;a[-1]=str(control);a+=[str(helper),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')];v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P']+flags;one=subprocess.check_output(a,cwd=r);a[-1]=str(b/'out-socket-group-delete-next/before/core/socket_misc.c');two=subprocess.check_output(a,cwd=r);assert one==two;results.append({'profile':label,'actual_calls':1179649,'preprocessing_identical':True});print(label,(work/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'actual_calls':2359298,'profiles':results,'inputs_unchanged':True,'scope':'Original core/socket_misc.c and original core/ip.c constant. Default four and separately configured zero source capacities, with compile-time assertions of each actual setting. Three size_t high patterns across all low16 lengths, 256 full byte patterns, three array positions and repeated reset; initially unwritten destination. Full array frames including source filters in positive-capacity profile. ASan/UBSan. All24 address bytes zero is observed for this native compiler/layout; it is not a portable padding theorem.'})
