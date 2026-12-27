"""Original DNS comparator versus an independent iterative label decoder."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'dns__dns_common.c';native=profile/'native-command.txt';src=w/'entry.c';src.write_text(r'''#include "core/net.h"
#include "dns/dns_common.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <stdint.h>
#include <locale.h>
_Static_assert(sizeof(DnsHeader)==12&&DNS_NAME_MAX_RECURSION==4,"reviewed profile");
typedef struct {unsigned count;uint8_t sizes[64];uint8_t bytes[64][63];} Name;
static unsigned fold(unsigned c){return c>='A'&&c<='Z'?c+('a'-'A'):c;}
static int decode(const uint8_t *data,size_t length,size_t pos,unsigned level,Name *name){
 name->count=0;while(level<4){if(pos<12||pos>=length)return 0;unsigned n=data[pos];if(n==0)return 1;if(n>=192){if(length-pos<2)return 0;pos=((n-192)*256)+data[pos+1];level++;continue;}if(n>63)return 0;pos++;if(n>length-pos||name->count>=64)return 0;name->sizes[name->count]=(uint8_t)n;for(unsigned i=0;i<n;i++)name->bytes[name->count][i]=(uint8_t)fold(data[pos+i]);name->count++;pos+=n;}return 0;
}
static int compare(const Name*a,const Name*b){unsigned labels=a->count<b->count?a->count:b->count;for(unsigned k=0;k<labels;k++){unsigned n=a->sizes[k]<b->sizes[k]?a->sizes[k]:b->sizes[k];for(unsigned j=0;j<n;j++){if(a->bytes[k][j]<b->bytes[k][j])return -1;if(a->bytes[k][j]>b->bytes[k][j])return 1;}if(a->sizes[k]<b->sizes[k])return -1;if(a->sizes[k]>b->sizes[k])return 1;}return(a->count>b->count)-(a->count<b->count);}
static int sign(int x){return(x>0)-(x<0);}
static int call(const uint8_t*a,size_t la,size_t pa,const uint8_t*b,size_t lb,size_t pb,unsigned level){return dnsCompareEncodedName((const DnsHeader*)a,la,pa,(const DnsHeader*)b,lb,pb,level);}
int main(void){
 assert(!strcmp(setlocale(LC_CTYPE,NULL),"C"));uint8_t a[80],b[80],oldA[80],oldB[80];Name na,nb;unsigned long total=0,valid=0,compressionMismatch=0,rootMismatch=0,backwardRootMismatch=0,tailMismatch=0,nulDifferentEqual=0,plain=0;
 const size_t lengths[]={13,14,80};
 for(unsigned word=0;word<65536;word++){
  memset(a,0,sizeof a);memset(b,0,sizeof b);a[12]=(uint8_t)(word>>8);a[13]=(uint8_t)word;memcpy(oldA,a,sizeof a);memcpy(oldB,b,sizeof b);
  for(unsigned li=0;li<3;li++)for(unsigned depth=0;depth<6;depth++){
   int va=decode(a,lengths[li],12,depth,&na),vb=decode(b,80,12,depth,&nb);int forward=call(a,lengths[li],12,b,80,12,depth),reverse=call(b,80,12,a,lengths[li],12,depth);total+=2;
   assert(memcmp(a,oldA,sizeof a)==0&&memcmp(b,oldB,sizeof b)==0);
   if(va&&vb){valid+=2;assert(dnsParseName((const DnsHeader*)a,lengths[li],12,depth)!=0&&dnsParseName((const DnsHeader*)b,80,12,depth)!=0);int expected=compare(&na,&nb);if(sign(forward)!=expected||sign(reverse)!=-expected){assert(na.count==0&&nb.count==0&&a[12]>=192&&forward==1&&reverse==-1);compressionMismatch+=2;rootMismatch+=2;}}
  }
 }
 for(unsigned ch=1;ch<128;ch++)for(unsigned depth=0;depth<3;depth++){
  memset(a,0,sizeof a);memset(b,0,sizeof b);a[12]=1;a[13]=(uint8_t)ch;b[12]=0;b[20]=1;b[21]=(uint8_t)ch;b[22]=192;b[23]=12;
  assert(decode(a,80,12,depth,&na)&&decode(b,80,20,depth,&nb)&&compare(&na,&nb)==0);assert(dnsParseName((const DnsHeader*)a,80,12,depth)!=0&&dnsParseName((const DnsHeader*)b,80,20,depth)!=0);assert(call(a,80,12,b,80,20,depth)==-1&&call(b,80,20,a,80,12,depth)==1);total+=2;compressionMismatch+=2;tailMismatch+=2;
 }
 for(unsigned depth=0;depth<3;depth++){memset(a,0,sizeof a);memset(b,0,sizeof b);b[20]=192;b[21]=12;assert(decode(a,80,12,depth,&na)&&decode(b,80,20,depth,&nb)&&compare(&na,&nb)==0);assert(dnsParseName((const DnsHeader*)a,80,12,depth)!=0&&dnsParseName((const DnsHeader*)b,80,20,depth)!=0);assert(call(a,80,12,b,80,20,depth)==-1&&call(b,80,20,a,80,12,depth)==1);total+=2;backwardRootMismatch+=2;}
 for(unsigned x=1;x<128;x++)for(unsigned y=1;y<128;y++){
  memset(a,0,sizeof a);memset(b,0,sizeof b);a[12]=1;a[13]=(uint8_t)x;b[12]=1;b[13]=(uint8_t)y;assert(decode(a,80,12,0,&na)&&decode(b,80,12,0,&nb));assert(sign(call(a,80,12,b,80,12,0))==compare(&na,&nb));total++;plain++;
 }
 for(unsigned x=0;x<256;x++)for(unsigned y=0;y<256;y++){
  memset(a,0,sizeof a);memset(b,0,sizeof b);a[12]=b[12]=3;a[13]=b[13]='a';a[15]=(uint8_t)x;b[15]=(uint8_t)y;assert(decode(a,80,12,0,&na)&&decode(b,80,12,0,&nb));assert(dnsParseName((const DnsHeader*)a,80,12,0)!=0&&dnsParseName((const DnsHeader*)b,80,12,0)!=0);assert(call(a,80,12,b,80,12,0)==0);total++;nulDifferentEqual+=compare(&na,&nb)!=0;
 }
 assert(call(NULL,SIZE_MAX,SIZE_MAX,NULL,SIZE_MAX,12,UINT32_MAX)==-2);assert(call(NULL,SIZE_MAX,0,NULL,SIZE_MAX,0,0)==-2);assert(call(a+80,0,0,NULL,0,0,0)==-2);total+=3;
 memset(a,0,sizeof a);a[12]=192;a[13]=12;for(unsigned depth=0;depth<6;depth++){assert(call(a,14,12,a,14,12,depth)==-2);total++;}
 assert(rootMismatch>0&&tailMismatch==762&&nulDifferentEqual==65228&&plain==16129);
 printf("calls=%lu valid_prefix_calls=%lu compression_mismatches=%lu root_mismatches=%lu tail_mismatches=%lu backward_root_mismatches=%lu nul_different_equal=%lu plain_matches=%lu\n",total,valid,compressionMismatch,rootMismatch,tailMismatch,backwardRootMismatch,nulDifferentEqual,plain);return 0;}
''');extra={src,native,profile/'config/net_config.h',run/'run-inputs.json',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(src);a+=['dns/dns_common.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'native')];v.command_run(a,w,'compile',timeout=120);v.command_run([str(w/'native')],w,'run',timeout=180);log=(w/'run.log').read_text();counts={k:int(n) for k,n in re.findall(r'(\w+)=(\d+)',log)};assert len(counts)==8;v.write_json(w/'result.json',{**counts,'original_target_parser_and_libc':True,'helper_replacements':[],'scope':'Finite safety and comparison diagnostics; independent iterative label decoder with ASCII case-folding. Valid-prefix mismatches have empty decoded names; compressed-tail and embedded-NUL pairs are checked separately. No surrounding protocol reachability claim.'});print(log,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
