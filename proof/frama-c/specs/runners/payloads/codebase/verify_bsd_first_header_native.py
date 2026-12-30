"""Exercise the BSD first ancillary-header helper with actual source under ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "core/bsd_socket_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(BSD_SOCKET_SUPPORT==ENABLED && sizeof(size_t)==8 && sizeof(CMSGHDR)==16,"Reviewed active BSD profile and widths");
static const CMSGHDR readonly_header={SIZE_MAX,-1,2147483647};
static const MSGHDR readonly_message={.msg_control=(void *)&readonly_header,.msg_controllen=SIZE_MAX};
int main(void) {
 MSGHDR msg,saved;CMSGHDR header,old_header;unsigned calls=0;
 const size_t high[]={0,UINT64_C(1)<<32,SIZE_MAX-UINT16_MAX};
 for(unsigned part=0;part<3;part++)for(unsigned low=0;low<65536;low++)for(unsigned kind=0;kind<3;kind++){
  memset(&msg,low%256,sizeof msg);memset(&header,(low+1)%256,sizeof header);
  msg.msg_controllen=high[part]+low;
  CMSGHDR *pointer=kind==0?NULL:kind==1?&header:(CMSGHDR *)&readonly_header;
  msg.msg_control=pointer;
  memcpy(&saved,&msg,sizeof msg);memcpy(&old_header,&header,sizeof header);
  CMSGHDR *expected=msg.msg_controllen<=sizeof(CMSGHDR)-1?NULL:pointer;
  assert(socketCmsgFirstHdr(&msg)==expected);calls++;
  assert(memcmp(&msg,&saved,sizeof msg)==0);assert(memcmp(&header,&old_header,sizeof header)==0);
  assert(readonly_header.cmsg_len==SIZE_MAX && readonly_header.cmsg_level==-1 && readonly_header.cmsg_type==2147483647);
 }
 assert(socketCmsgFirstHdr(NULL)==NULL);calls++;
 for(size_t length=0;length<sizeof(CMSGHDR);length++){
  MSGHDR unwritten;unwritten.msg_controllen=length;
  assert(socketCmsgFirstHdr(&unwritten)==NULL);calls++;
 }
 CMSGHDR unwritten_header;msg.msg_controllen=SIZE_MAX;msg.msg_control=&unwritten_header;
 assert(socketCmsgFirstHdr(&msg)==&unwritten_header);calls++;
 assert(socketCmsgFirstHdr((MSGHDR *)&readonly_message)==&readonly_header);calls++;
 assert(readonly_message.msg_controllen==SIZE_MAX);
 assert(calls==589843);printf("actual_calls=%u; full-width length partitions, NULL/live/readonly pointers, unwritten fields and no-write frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'scope':'Three size_t high partitions times every uint16 low part times NULL/live/readonly header pointers; NULL message, every short length with unwritten control field, unwritten header content and actual static const message. Complete message and header frames for patterned calls. No header-content reads. ASan/UBSan.'});print(text)
