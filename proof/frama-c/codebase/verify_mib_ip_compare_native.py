"""ASan/UBSan IP comparator checks with an unsigned-byte ordering oracle and whole-object frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mibs__mib_common.c';src=profile/'native-command.txt';control=w/'control.c'
control.write_text(r'''#include "mibs/mib_common.c"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && offsetof(IpAddr,ipv4Addr)==sizeof(size_t) && sizeof(IpAddr)==24,"Reviewed layout");
static unsigned long calls;
static int reference(const IpAddr *a,const IpAddr *b){
 if(a->length<b->length)return -1;if(a->length>b->length)return 1;
 const unsigned char *x=(const unsigned char *)a+sizeof(size_t),*y=(const unsigned char *)b+sizeof(size_t);
 for(size_t k=0;k<a->length;k++){if(x[k]<y[k])return -1;if(x[k]>y[k])return 1;}return 0;
}
static void check(const IpAddr *a,const IpAddr *b){
 unsigned char x[sizeof(IpAddr)],y[sizeof(IpAddr)];memcpy(x,a,sizeof x);memcpy(y,b,sizeof y);
 int expected=reference(a,b),got=mibCompIpAddr(a,b);calls++;
 assert((got>0)-(got<0)==expected && memcmp(x,a,sizeof x)==0 && memcmp(y,b,sizeof y)==0);
}
int main(void){
 for(unsigned pair=0;pair<65536;pair++)for(size_t n=0;n<=16;n++)for(unsigned mode=0;mode<3;mode++){
  IpAddr a,b;memset(&a,0x39,sizeof a);memset(&b,0x71,sizeof b);a.length=b.length=n;
  unsigned char *x=(unsigned char *)&a+sizeof(size_t),*y=(unsigned char *)&b+sizeof(size_t);
  for(unsigned k=0;k<16;k++)x[k]=y[k]=(unsigned char)(pair/(k+1)+k*37);
  if(n && mode==1){x[0]=(unsigned char)(pair/256);y[0]=(unsigned char)pair;}
  if(n && mode==2){x[n-1]=(unsigned char)(pair/256);y[n-1]=(unsigned char)pair;}
  const IpAddr readonly=b;check(&a,mode==0?&a:&readonly);
 }
 const size_t edges[]={0,1,4,16,UINT32_MAX,(size_t)UINT32_MAX+1,SIZE_MAX-1,SIZE_MAX};
 for(unsigned i=0;i<8;i++)for(unsigned j=0;j<8;j++)if(i!=j || i==0){IpAddr a,b;memset(&a,0x21,sizeof a);memset(&b,0x62,sizeof b);a.length=edges[i];b.length=edges[j];check(&a,&b);}
 IpAddr a,b;a.length=0;b.length=SIZE_MAX;
 assert(mibCompIpAddr(&a,&b)==-1);calls++;assert(mibCompIpAddr(&b,&a)==1);calls++;
 b.length=0;assert(mibCompIpAddr(&a,&b)==0);calls++;
 a.length=b.length=1;((unsigned char *)&a)[sizeof(size_t)]=255;((unsigned char *)&b)[sizeof(size_t)]=128;
 assert(mibCompIpAddr(&a,&b)>0);calls++;assert(mibCompIpAddr(&a,&a)==0);calls++;
 assert(calls==3342398);printf("actual_calls=%lu; unsigned-byte sign oracle, length0..16, exhaustive byte pairs, full size_t unequal lengths, self/read-only inputs, unwritten suffix and complete frames\n",calls);
}
''')
extra={src,control,pathlib.Path(__file__),profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();assert 'actual_calls=3342398;' in text;v.write_json(w/'result.json',{'actual_calls':3342398,'inputs_unchanged':True});print(text,flush=True)
