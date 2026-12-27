"""Exercise actual ancillary-header traversal, guarded fields and alignment/progress diagnostics."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__bsd_socket_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/bsd_socket.h"
#include "core/bsd_socket_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(BSD_SOCKET_SUPPORT==ENABLED && sizeof(CMSGHDR)==16 && _Alignof(CMSGHDR)==8 && sizeof(int_t)==4 && sizeof(size_t)==8,"Pinned x86_64 ABI");
typedef struct {uint64_t before[2];CMSGHDR h[32];uint64_t after[2];} Storage;
static Storage data,snapshot;static unsigned long regular,nulls,shorts,rejected,readonly_calls,partial,wrap_self;
static CMSGHDR *expected(MSGHDR *m,CMSGHDR *h,unsigned index){
 size_t len=h->cmsg_len;if(len<16 || len>m->msg_controllen)return NULL;
 size_t aligned=len+(4-len%4)%4;size_t n=index*16+aligned;
 return n+16<=m->msg_controllen?(CMSGHDR*)((unsigned char*)m->msg_control+n):NULL;
}
int main(int argc,char **argv){
 if(argc>1){
  memset(&data,0,sizeof data);MSGHDR m;m.msg_control=data.h;m.msg_controllen=64;data.h[0].cmsg_len=17;CMSGHDR *p=socketCmsgNextHdr(&m,&data.h[0]);
  assert((unsigned char*)p==(unsigned char*)data.h+20);assert((uintptr_t)p%_Alignof(CMSGHDR)==4);printf("alignment diagnostic: length17 => offset20, required alignment8; dereference follows in harness\n");fflush(stdout);return p->cmsg_level;
 }
 (void)argv;
 static const CMSGHDR read_header={16,0,0};static const MSGHDR read_msg={.msg_controllen=15};
 for(uint32_t s=0;s<65536;s++){
  memset(&data,s&255,sizeof data);unsigned index=s%16;MSGHDR m,old;memset(&m,0xAB,sizeof m);m.msg_control=data.h;m.msg_controllen=sizeof data.h;
  size_t lengths[]={16+8*(s%128),s%16,SIZE_MAX,SIZE_MAX-2};
  for(unsigned k=0;k<4;k++){
   data.h[index].cmsg_len=lengths[k];memcpy(&snapshot,&data,sizeof data);memcpy(&old,&m,sizeof m);CMSGHDR *want=expected(&m,&data.h[index],index);CMSGHDR *got=socketCmsgNextHdr(&m,&data.h[index]);assert(got==want);assert(!memcmp(&data,&snapshot,sizeof data));assert(!memcmp(&m,&old,sizeof m));regular++;
  }
  MSGHDR uninit;CMSGHDR uninit_h;assert(socketCmsgNextHdr(NULL,NULL)==NULL);assert(socketCmsgNextHdr(&uninit,NULL)==NULL);assert(socketCmsgNextHdr(NULL,&uninit_h)==NULL);nulls+=3;
  uninit_h.cmsg_len=s%16;assert(socketCmsgNextHdr(&uninit,&uninit_h)==NULL);shorts++;
  uninit_h.cmsg_len=SIZE_MAX;uninit.msg_controllen=s;assert(socketCmsgNextHdr(&uninit,&uninit_h)==NULL);rejected++;
  assert(socketCmsgNextHdr((MSGHDR*)&read_msg,(CMSGHDR*)&read_header)==NULL);readonly_calls++;
  for(unsigned k=0;k<3;k++){
   m.msg_controllen=SIZE_MAX;data.h[index].cmsg_len=SIZE_MAX-k;memcpy(&snapshot,&data,sizeof data);memcpy(&old,&m,sizeof m);CMSGHDR *got=socketCmsgNextHdr(&m,&data.h[index]);assert(got==&data.h[index]);assert(!memcmp(&data,&snapshot,sizeof data));assert(!memcmp(&m,&old,sizeof m));wrap_self++;
  }
 }
 CMSGHDR h[2];MSGHDR m;h[0].cmsg_len=16;m.msg_control=h;m.msg_controllen=sizeof h;assert(socketCmsgNextHdr(&m,&h[0])==&h[1]);assert(h[0].cmsg_len==16 && m.msg_control==h && m.msg_controllen==sizeof h);partial++;
 printf("regular=%lu; null=%lu; short=%lu; rejected=%lu; readonly=%lu; partial=%lu; wrap_self=%lu; actual body, aligned traversal, guarded partial reads and full initialized frames passed\n",regular,nulls,shorts,rejected,readonly_calls,partial,wrap_self);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/bsd_socket_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|null|short|rejected|readonly|partial|wrap_self)=(\d+);',s)};assert len(counts)==7;counts.update(actual_source_bodies=True,omitted_definitions=[])
 try:v.command_run([str(w/'control'),'alignment'],w,'alignment-probe')
 except RuntimeError as e:
  s=(w/'alignment-probe.log').read_text();assert 'offset20' in s and 'misaligned address' in s and 'requires 8 byte alignment' in s;counts['alignment_probe']='Expected UBSan failure in harness dereference of actual returned offset20 pointer'
 else:raise AssertionError('Expected alignment diagnostic')
 v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
