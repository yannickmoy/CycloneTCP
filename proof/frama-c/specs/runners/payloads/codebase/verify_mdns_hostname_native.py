"""Defined mDNS hostname-renaming cases and guarded conversion-boundary diagnostics."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'mdns__mdns_responder_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "mdns/mdns_responder.h"
#include "mdns/mdns_responder_misc.h"
#include <assert.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(MDNS_RESPONDER_MAX_HOSTNAME_LEN==32&&NET_MAX_HOSTNAME_LEN==24&&INT_MAX==2147483647,"Reviewed capacities and int width");
static struct {unsigned char before[16];MdnsResponderContext c;unsigned char after[16];} object,expected;
static unsigned long plain,numeric,skipped,above_int_max,stalled;
static size_t decimal(char *out,uint32_t value){char reversed[10];size_t n=0,k=0;do{reversed[n++]=(char)('0'+value%10);value/=10;}while(value);while(n)out[k++]=reversed[--n];out[k]=0;return k;}
static void check(const char *input,size_t base,uint32_t next,int hasNumeric,unsigned pattern){
 size_t oldLength=strlen(input);memset(&object,pattern&255,sizeof object);memcpy(object.c.hostname,input,oldLength+1);memcpy(&expected,&object,sizeof object);char digits[11];size_t m=decimal(digits,next);
 if(hasNumeric){expected.c.hostname[base]=0;numeric++;}else plain++;
 if(base+m<=NET_MAX_HOSTNAME_LEN){size_t end=base+m>oldLength?base+m:oldLength;memset(expected.c.hostname+base,'0',end-base-m);memcpy(expected.c.hostname+end-m,digits,m+1);}else skipped++;
 mdnsResponderChangeHostname(&object.c);assert(memcmp(&object,&expected,sizeof object)==0&&strlen(object.c.hostname)<=MDNS_RESPONDER_MAX_HOSTNAME_LEN);above_int_max+=hasNumeric&&next==UINT32_C(2147483648);
}
int main(int argc,char **argv){
 if(argc>1){
  if(!strcmp(argv[1],"guard")){assert(argc==3);int value=atoi(argv[2]);return value==0;}
  memset(&object,0,sizeof object);
  if(!strcmp(argv[1],"repeat-boundary")){strcpy(object.c.hostname,"X2147483647");mdnsResponderChangeHostname(&object.c);assert(!strcmp(object.c.hostname,"X2147483648"));}
  else strcpy(object.c.hostname,"X2147483648");
  mdnsResponderChangeHostname(&object.c);return 1;
 }
 char input[33],digits[11];
 for(unsigned byte=1;byte<=255;byte++)if(byte<'0'||byte>'9')for(size_t n=0;n<=32;n++){memset(input,byte,n);input[n]=0;check(input,n,2,0,byte+n);}
 const size_t bases[]={0,1,13,14,20,23,24,31};
 for(uint32_t sample=0;sample<=65536;sample++){
  uint32_t value=sample==65536?INT_MAX:sample*UINT32_C(32768);size_t dn=decimal(digits,value);
  for(size_t j=0;j<sizeof bases/sizeof bases[0];j++)for(unsigned style=0;style<4;style++){
   size_t base=bases[j],width=style==0?dn:style==1?10:style==2?20:32-base;if(width<dn||base+width>32)continue;
   memset(input,'A',base);memset(input+base,'0',width-dn);memcpy(input+base+width-dn,digits,dn+1);check(input,base,value+1,1,sample+j+style);
  }
 }
 for(uint32_t value=9;value<=999999999;value=value*10+9){size_t dn=decimal(digits,value);input[0]='A';memcpy(input+1,digits,dn+1);check(input,1,value+1,1,value);}
 MdnsResponderContext partial;partial.hostname[0]=0;mdnsResponderChangeHostname(&partial);assert(!strcmp(partial.hostname,"2"));plain++;
 for(size_t n=24;n<=32;n++){memset(&object,0,sizeof object);memset(object.c.hostname,'A',n);memcpy(&expected,&object,sizeof object);mdnsResponderChangeHostname(&object.c);assert(!memcmp(&object,&expected,sizeof object));mdnsResponderChangeHostname(&object.c);assert(!memcmp(&object,&expected,sizeof object));stalled+=2;}
 printf("plain=%lu; numeric=%lu; skipped=%lu; next_above_int_max=%lu; stalled=%lu; original bodies/libc and independent decimal/padding/frame checks passed\n",plain,numeric,skipped,above_int_max,stalled);
}
''')
guard=w/'atoi_guard.c';guard.write_text(r'''#include <stdlib.h>
#include <stdio.h>
#include <limits.h>
int __real_atoi(const char *text);
int __wrap_atoi(const char *text){char *end;unsigned long long value=strtoull(text,&end,10);if(end!=text&&value>(unsigned long long)INT_MAX){fprintf(stderr,"out-of-int-range atoi argument: %s; value=%llu; INT_MAX=%d\n",text,value,INT_MAX);abort();}return __real_atoi(text);}
''');extra={src,control,guard,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['mdns/mdns_responder_misc.c','-O1','-g','-fno-inline','-fno-builtin-atoi','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile',timeout=120);v.command_run([str(w/'control')],w,'run',timeout=180);log=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(plain|numeric|skipped|next_above_int_max|stalled)=(\d+);',log)};assert len(counts)==5
 guarded=list(a);guarded[guarded.index('-o')+1]=str(w/'guarded');guarded +=[str(guard),'-Wl,--wrap=atoi'];v.command_run(guarded,w,'compile-guarded',timeout=120);diagnostics=[]
 for name,argv in [('direct-overflow',['out-of-range']),('repeat-boundary',['repeat-boundary']),('positive-guard',['guard','2147483648'])]:
  command=[str(w/'guarded')]+argv;v.write_json(w/(name+'-command.json'),command);cp=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=30);(w/(name+'.log')).write_bytes(cp.stdout);assert cp.returncode==-6,(name,cp.returncode);assert b'value=2147483648; INT_MAX=2147483647' in cp.stdout;diagnostics.append({'name':name,'returncode':cp.returncode,'atoi_intercepted_before_out_of_range_conversion':True})
 v.write_json(w/'result.json',{**counts,'ordinary_tests_original_sources_and_libc':True,'omitted_definitions':[],'diagnostics':diagnostics,'diagnostic_interposition':'Only diagnostic binary wraps atoi, checks range and aborts before out-of-range conversion; original target body unchanged.'});print(log,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
