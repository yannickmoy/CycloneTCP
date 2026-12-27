"""Finite native reverse-name checks against independent arithmetic encoders."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'dns__dns_common.c';src=w/'test.c';src.write_text(r'''
#include "core/net.h"
#include "dns/dns_common.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
static unsigned long count4,count6;
static unsigned dec(unsigned x,char *s){unsigned n=0;if(x>=100)s[n++]='0'+x/100;if(x>=10)s[n++]='0'+x/10%10;s[n++]='0'+x%10;return n;}
static void check4(uint32_t x){
 struct {unsigned char before[16];char out[16];unsigned char after[16];} box;
 unsigned char bytes[4];char expect[16];unsigned n=0;memset(&box,0xa5,sizeof(box));memset(expect,0xa5,sizeof(expect));memcpy(bytes,&x,4);
 for(unsigned i=0;i<4;i++){n+=dec(bytes[3-i],expect+n);if(i<3)expect[n++]='.';}expect[n]=0;
 dnsGenerateIpv4ReverseName(x,box.out);assert(memcmp(box.out,expect,16)==0);
 for(unsigned i=0;i<16;i++){assert(box.before[i]==0xa5);assert(box.after[i]==0xa5);}count4++;
}
static void check6(const Ipv6Addr *a){
 struct {unsigned char before[16];char out[64];unsigned char after[16];} box;
 unsigned char old[16];char expect[64];memcpy(old,a->b,16);memset(&box,0xa5,sizeof(box));
 static const char digits[]="0123456789abcdef";
 for(unsigned i=0;i<32;i++){unsigned x=old[15-i/2];unsigned nibble=i%2?x/16:x%16;expect[2*i]=digits[nibble];expect[2*i+1]=i<31?'.':0;}
 dnsGenerateIpv6ReverseName(a,box.out);assert(memcmp(box.out,expect,64)==0);assert(memcmp(old,a->b,16)==0);
 for(unsigned i=0;i<16;i++){assert(box.before[i]==0xa5);assert(box.after[i]==0xa5);}count6++;
}
int main(void){
 _Static_assert(DNS_MAX_IPV4_REVERSE_NAME_LEN==15,"IPv4 capacity");_Static_assert(DNS_MAX_IPV6_REVERSE_NAME_LEN==63,"IPv6 capacity");
 for(uint32_t x=0;x<65536;x++){check4(x);check4(x<<16);check4(x|x<<16);check4(x|((65535-x)<<16));}
 Ipv6Addr a;for(unsigned i=0;i<16;i++){memset(a.b,0xa5,16);for(unsigned x=0;x<256;x++){a.b[i]=x;check6(&a);}}
 for(unsigned i=0;i<16;i++){memset(a.b,0xa5,16);for(unsigned x=0;x<65536;x++){a.b[i]=x;a.b[(i+1)%16]=x>>8;check6(&a);}}
 static const Ipv6Addr fixed={.b={255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255}};check6(&fixed);memset(a.b,0,16);check6(&a);
 printf("ipv4=%lu ipv6=%lu\n",count4,count6);return 0;
}
''')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a=a[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-omit-frame-pointer','dns/dns_common.c',str(src),'-Wl,--gc-sections','-o',str(w/'test')];extra={pathlib.Path(__file__),src,profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 v.command_run(a,w,'compile',120);v.command_run([str(w/'test')],w,'run',180);s=(w/'run.log').read_text();m=re.fullmatch(r'ipv4=(\d+) ipv6=(\d+)\n',s);assert m;s4,s6=map(int,m.groups());assert s4==262144 and s6==1052674;v.write_json(w/'result.json',{'ipv4':s4,'ipv6':s6,'original_target_and_libc':True,'helper_replacements':[],'scope':'Finite disjoint-buffer tests, arithmetic reference encoders, complete destination frames/canaries and source preservation; no network activity'});print(s,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
