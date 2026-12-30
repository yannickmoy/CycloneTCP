"""Check defined renaming cases and intercept out-of-int-range atoi calls."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'dns_sd__dns_sd_responder_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include <assert.h>
#include <limits.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(DNS_SD_MAX_INSTANCE_NAME_LEN==32 && INT_MAX==2147483647,"Reviewed name capacity and int width");
static DnsSdResponderService service,expected;static unsigned long plain,suffix,skipped,wrap_boundary;
static size_t decimal_suffix(char *out,uint32_t value){
 char reverse[10];size_t n=0,k=0;do{reverse[n++]=(char)('0'+value%10);value/=10;}while(value);
 out[k++]=' ';out[k++]='(';while(n)out[k++]=reverse[--n];out[k++]=')';out[k]=0;return k;
}
static void check(const char *input,size_t base,uint32_t next,int numeric,unsigned pattern){
 memset(&service,pattern&255,sizeof service);memcpy(service.instanceName,input,strlen(input)+1);memcpy(&expected,&service,sizeof service);
 char tail[16];size_t m=decimal_suffix(tail,next);
 if(numeric){expected.instanceName[base]=0;suffix++;}else plain++;
 if(base+m<=DNS_SD_MAX_INSTANCE_NAME_LEN)memcpy(expected.instanceName+base,tail,m+1);else skipped++;
 dnsSdResponderChangeInstanceName(&service);assert(!memcmp(&service,&expected,sizeof service));assert(strlen(service.instanceName)<=DNS_SD_MAX_INSTANCE_NAME_LEN);
 wrap_boundary+=numeric && next==UINT32_C(2147483648);
}
int main(int argc,char **argv){
 if(argc>1){
  if(!strcmp(argv[1],"guard")){assert(argc==3);int value=atoi(argv[2]);return value==0;}
  memset(&service,0,sizeof service);
  if(!strcmp(argv[1],"repeat-boundary")){strcpy(service.instanceName,"X (2147483647)");dnsSdResponderChangeInstanceName(&service);assert(!strcmp(service.instanceName,"X (2147483648)"));}
  else strcpy(service.instanceName,"X (2147483648)");
  dnsSdResponderChangeInstanceName(&service);return 1;
 }
 char input[33];
 for(unsigned byte=1;byte<=255;byte++)if(byte!=')')for(size_t n=0;n<=32;n++){
  memset(input,byte,n);input[n]=0;check(input,n,2,0,byte+n);
 }
 const size_t bases[]={0,1,18,19,20,21,28};
 for(uint32_t sample=0;sample<=65536;sample++){
  uint32_t value=sample==65536?INT_MAX:sample*UINT32_C(32768);
  for(size_t j=0;j<sizeof bases/sizeof bases[0];j++)for(unsigned style=0;style<2;style++){
   size_t base=bases[j];memset(input,'A',base);
   int n=snprintf(input+base,sizeof input-base,style?"%u)":" (%u)",value);
   if(n<0 || (size_t)n>=sizeof input-base)continue;
   check(input,base,value+1,1,sample+j+style);
  }
 }
 check("A)",1,1,1,17);check("A()",2,1,1,18);check("A (9)",1,10,1,19);
 DnsSdResponderService partial;partial.instanceName[0]=0;dnsSdResponderChangeInstanceName(&partial);assert(!strcmp(partial.instanceName," (2)"));plain++;
 printf("plain=%lu; suffix=%lu; skipped=%lu; next_above_int_max=%lu; actual bodies and libc, independent decimal formatting, full service frames, all byte values except final bracket, capacity boundaries and partial inputs passed\n",plain,suffix,skipped,wrap_boundary);
}
''')
guard=w/'atoi_guard.c';guard.write_text(r'''#include <stdlib.h>
#include <stdio.h>
#include <limits.h>
int __real_atoi(const char *text);
int __wrap_atoi(const char *text){
 char *end;unsigned long long value=strtoull(text,&end,10);
 if(end!=text && value>(unsigned long long)INT_MAX){fprintf(stderr,"out-of-int-range atoi argument: %s; value=%llu; INT_MAX=%d\n",text,value,INT_MAX);abort();}
 return __real_atoi(text);
}
''');extra={src,control,guard,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['dns_sd/dns_sd_responder_misc.c','-O1','-g','-fno-inline','-fno-builtin-atoi','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(plain|suffix|skipped|next_above_int_max)=(\d+);',text)};assert len(counts)==4
 guarded=list(a);guarded[guarded.index('-o')+1]=str(w/'guarded');guarded +=[str(guard),'-Wl,--wrap=atoi'];v.command_run(guarded,w,'compile-guarded');diagnostics=[]
 for name,argv in [('direct-overflow',['out-of-range']),('repeat-boundary',['repeat-boundary']),('positive-guard',['guard','2147483648'])]:
  command=[str(w/'guarded')]+argv;v.write_json(w/(name+'-command.json'),command);result=subprocess.run(command,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(w/(name+'.log')).write_bytes(result.stdout);assert result.returncode==-6,(name,result.returncode);assert b'value=2147483648; INT_MAX=2147483647' in result.stdout;diagnostics.append({'name':name,'returncode':result.returncode,'atoi_intercepted_before_undefined_conversion':True})
 v.write_json(w/'result.json',{**counts,'ordinary_tests_original_sources_and_libc':True,'omitted_definitions':[],'diagnostics':diagnostics,'diagnostic_interposition':'Only diagnostic binary wraps atoi, checks range and aborts before out-of-range conversion; original target body unchanged.'});print(text,flush=True);print('Three range-guard controls reached SIGABRT; the defined INT_MAX case generates an out-of-range suffix for the next call.',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
