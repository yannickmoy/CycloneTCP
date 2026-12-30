"""Exercise actual multicast-group creation across capacities and source aliases."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__socket_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "core/socket_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(SOCKET_MAX_MULTICAST_GROUPS==PROOF_GROUPS && SOCKET_MAX_MULTICAST_SOURCES==PROOF_SOURCES,"Requested capacities");
_Static_assert(sizeof(IpAddr)==24,"Reviewed address layout");
int main(void){unsigned long calls=0;
#if SOCKET_MAX_MULTICAST_GROUPS > 0
 Socket socket,expected;IpAddr external,saved;const size_t lengths[]={0,1,4,16,SIZE_MAX,(size_t)UINT32_MAX+1};
 for(unsigned seed=0;seed<256;seed++)for(unsigned mask=0;mask<(1U<<SOCKET_MAX_MULTICAST_GROUPS);mask++)for(unsigned choice=0;choice<=SOCKET_MAX_MULTICAST_GROUPS;choice++)for(unsigned li=0;li<6;li++){
  memset(&socket,(unsigned char)seed,sizeof socket);memset(&external,(unsigned char)(255-seed),sizeof external);external.length=lengths[li];int first=-1;
  for(unsigned k=0;k<SOCKET_MAX_MULTICAST_GROUPS;k++){socket.multicastGroups[k].addr.length=(mask&(1U<<k))?lengths[li]?lengths[li]:1:0;for(unsigned j=0;j<16;j++)socket.multicastGroups[k].addr.ipv6Addr.b[j]=(uint8_t)(seed+17*k+31*j);if(first<0 && socket.multicastGroups[k].addr.length==0)first=(int)k;}
  const IpAddr *source=choice==SOCKET_MAX_MULTICAST_GROUPS?&external:&socket.multicastGroups[choice].addr;memcpy(&saved,source,sizeof saved);memcpy(&expected,&socket,sizeof socket);
  if(first>=0){memcpy(&expected.multicastGroups[first].addr,&saved,sizeof saved);
#if SOCKET_MAX_MULTICAST_SOURCES > 0
   expected.multicastGroups[first].filterMode=IP_FILTER_MODE_EXCLUDE;expected.multicastGroups[first].numSources=0;
#endif
  }
  SocketMulticastGroup *result=socketCreateMulticastGroupEntry(&socket,source);calls++;assert(result==(first<0?NULL:&socket.multicastGroups[first]));assert(memcmp(&socket,&expected,sizeof socket)==0);
 }
 for(unsigned seed=0;seed<256;seed++){
  memset(&socket,(unsigned char)seed,sizeof socket);for(unsigned k=0;k<SOCKET_MAX_MULTICAST_GROUPS;k++)socket.multicastGroups[k].addr.length=(size_t)seed+1;memcpy(&expected,&socket,sizeof socket);assert(socketCreateMulticastGroupEntry(&socket,NULL)==NULL);calls++;assert(memcmp(&socket,&expected,sizeof socket)==0);
 }
 {Socket fresh;for(unsigned k=0;k<SOCKET_MAX_MULTICAST_GROUPS;k++)fresh.multicastGroups[k].addr.length=1;assert(socketCreateMulticastGroupEntry(&fresh,NULL)==NULL);calls++;fresh.multicastGroups[SOCKET_MAX_MULTICAST_GROUPS-1].addr.length=0;memset(&external,0xA5,sizeof external);external.length=SIZE_MAX;SocketMulticastGroup *result=socketCreateMulticastGroupEntry(&fresh,&external);calls++;assert(result==&fresh.multicastGroups[SOCKET_MAX_MULTICAST_GROUPS-1]);assert(memcmp(&result->addr,&external,sizeof external)==0);
#if SOCKET_MAX_MULTICAST_SOURCES > 0
  assert(result->filterMode==IP_FILTER_MODE_EXCLUDE && result->numSources==0);
#endif
 }
#else
 assert(socketCreateMulticastGroupEntry(NULL,NULL)==NULL);calls++;
#endif
 printf("actual_calls=%lu; groups=%u; sources=%u; first-free selection, source aliases and complete socket frames passed\n",calls,(unsigned)SOCKET_MAX_MULTICAST_GROUPS,(unsigned)SOCKET_MAX_MULTICAST_SOURCES);
}
''')
configs=[];extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'}
for groups,sources in [(1,4),(1,0),(4,4),(4,0),(0,0)]:
 d=out/f'g{groups}-s{sources}';d.mkdir();cfg=d/'config';cfg.mkdir();h=cfg/'net_config.h';h.write_text('#include "'+str(profile/'config/net_config.h')+'"\n#undef SOCKET_MAX_MULTICAST_GROUPS\n#define SOCKET_MAX_MULTICAST_GROUPS '+str(groups)+'\n#undef SOCKET_MAX_MULTICAST_SOURCES\n#define SOCKET_MAX_MULTICAST_SOURCES '+str(sources)+'\n');extra.add(h);configs.append((d,cfg,groups,sources))
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);results=[]
try:
 for d,cfg,groups,sources in configs:
  flags=['-I'+str(cfg),'-DPROOF_GROUPS='+str(groups),'-DPROOF_SOURCES='+str(sources)];a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[1:1]=flags;a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');text=(d/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;expected=1 if groups==0 else 256*(1<<groups)*(groups+1)*6+258;assert int(m[1])==expected
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P']+flags;one=subprocess.check_output(a);a[-1]=str(b/'out-socket-group-create-next/before/core/socket_misc.c');two=subprocess.check_output(a);assert one==two;results.append({'groups':groups,'sources':sources,'actual_calls':expected,'preprocessing_identical':True});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'actual_calls':sum(x['actual_calls'] for x in results),'profiles':results,'scope':'Original full C unit, capacities1/4 groups and0/4 sources, plus disabled-group constant-return control. All256 byte seeds, every occupancy mask, external and each-table-entry source, six size_t length partitions, full-table NULL and minimally initialized last-slot success. Complete socket-byte frames, exact first-free address and metadata; native union/layout coverage only.'})
