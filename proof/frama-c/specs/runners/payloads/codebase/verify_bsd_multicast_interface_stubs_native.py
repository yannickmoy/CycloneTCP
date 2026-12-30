"""ASan/UBSan checks of actual multicast-interface length-check stubs."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';native=profile/'native-command.txt';control=out/'control.c';items=json.load((b/'bsd-multicast-interface-stubs-contexts.json').open())
s=r'''#include "core/bsd_socket_options.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#ifdef NDEBUG
#error Native controls require active assertions
#endif
_Static_assert(IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && sizeof(IN_ADDR)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature, IN_ADDR layout and signed length");
static const Socket readonlySocket={0};
static const struct in_addr readonlyAddress={0};
'''
for t in items:
 s+=r'''
static unsigned long check_FN(void){
 Socket sockets[3],expected[3];struct in_addr address,wantedAddress;unsigned long calls=0;
 socklen_t lengths[]={INT_MIN,-1,0,3,4,5,INT_MAX};
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned kind=0;kind<3;kind++)for(unsigned input=0;input<3;input++)for(unsigned len=0;len<7;len++){
  if(kind==2 && lengths[len]<4)continue;
  memset(sockets,pattern,sizeof sockets);memcpy(expected,sockets,sizeof sockets);memset(&address,pattern,sizeof address);memcpy(&wantedAddress,&address,sizeof address);
  unsigned slot=pattern%3;Socket *handles[]={NULL,&sockets[slot],sockets+3};const struct in_addr *inputs[]={NULL,&address,&address+1};
  int_t status=lengths[len]<4?SOCKET_ERROR:SOCKET_SUCCESS;if(kind==1 && status==SOCKET_ERROR)expected[slot].errnoCode=EFAULT;
  assert(FN(handles[kind],inputs[input],lengths[len])==status);calls++;
  assert(memcmp(sockets,expected,sizeof sockets)==0);assert(memcmp(&address,&wantedAddress,sizeof address)==0);
 }
 unsigned char originalSocket[sizeof readonlySocket],originalAddress[sizeof readonlyAddress];memcpy(originalSocket,&readonlySocket,sizeof readonlySocket);memcpy(originalAddress,&readonlyAddress,sizeof readonlyAddress);
 const struct in_addr *inputs[]={NULL,&readonlyAddress,&readonlyAddress+1};
 for(unsigned len=4;len<7;len++)for(unsigned input=0;input<3;input++){
  assert(FN((Socket *)&readonlySocket,inputs[input],lengths[len])==SOCKET_SUCCESS);calls++;
  assert(memcmp(originalSocket,&readonlySocket,sizeof readonlySocket)==0);assert(memcmp(originalAddress,&readonlyAddress,sizeof readonlyAddress)==0);
 }
 Socket fresh;assert(FN(&fresh,NULL,0)==SOCKET_ERROR);assert(fresh.errnoCode==EFAULT);calls++;
 assert(FN(&fresh,NULL,INT_MAX)==SOCKET_SUCCESS);assert(fresh.errnoCode==EFAULT);calls++;
 assert(calls==13067UL);return calls;
}
'''.replace('FN',t['fn'])
s+='int main(void){unsigned long calls=0;\n'+''.join('calls+=check_'+t['fn']+'();\n' for t in items)+f'assert(calls=={len(items)*13067}UL);'+r'printf("actual_calls=%lu; actual length-check stubs and errno helper; NULL/live/unused one-past/read-only controls and complete frames passed\n",calls);}'+'\n';control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',run/'run-inputs.json',b/'bsd-multicast-interface-stubs-contexts.json'}|set(profile.glob('*/interfaces/*.c'))|set(profile.glob('*/command.txt'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==len(items)*13067
v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_function':13067,'inputs_unchanged':True,'scope':'Original length-check stubs and core/bsd_socket_misc.c; ASan/UBSan, assertions enabled.256 object patterns, NULL/live socket handles for all seven signed lengths, unused one-past handles on success only, NULL/live/one-past address pointers, three live socket positions, read-only socket/address success controls, complete Socket/address frames, two minimally initialized calls. No interface-selection behavior is implemented or claimed.'});print(text)
