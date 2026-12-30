"""Native name setter errors, copied prefixes and complete object/source frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();run=a.run.resolve();out=a.out.resolve();out.mkdir();results=[]
for item in json.load((b/'net-name-setters-contexts.json').open()):
 fn=item['fn'];field=item['field'];cap=item['capacity'];other='hostname' if field=='name' else 'name';othercap=24 if field=='name' else 8;expected=20228 if field=='name' else 36612;w=out/fn;w.mkdir();profile=run/'core__net.c';native=profile/'native-command.txt';control=w/'control.c'
 text=r'''#include "core/net.c"
#include "os_port_none.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>
_Static_assert(NET_MAX_IF_NAME_LEN==8 && NET_MAX_HOSTNAME_LEN==24 && CHAR_MIN==-128,"Reviewed name profile");
static unsigned long count=0;
static void check(unsigned seed,unsigned length,unsigned variant,int mutate,unsigned value,int alias){
 NetContext context,old_context;NetInterface iface,want;char_t source[CAP+3],old_source[CAP+3];memset(&context,0x71,sizeof context);memset(&iface,0x29,sizeof iface);iface.netContext=&context;memset(source,0x35,sizeof source);
 char_t *input=alias?iface.OTHER:source;
 for(unsigned k=0;k<length;k++)input[k]=(char_t)(1+(seed+k*17)%255);input[length]=0;if(mutate>=0)input[mutate]=(char_t)value;
 size_t n=0;while(input[n]!=0)n++;
 NetInterface *arg=variant==1?NULL:variant==3&&n>CAP?&iface+1:&iface;const char_t *name=variant==2?NULL:variant==1?source+CAP+3:input;
 memcpy(&old_context,&context,sizeof context);memcpy(&want,&iface,sizeof iface);memcpy(old_source,source,sizeof source);error_t error;
 if(!arg||!name)error=ERROR_INVALID_PARAMETER;
 else if(n>CAP)error=ERROR_INVALID_LENGTH;
 else{error=NO_ERROR;for(size_t k=0;k<=n;k++)want.FIELD[k]=input[k];}
 error_t got=FUNCTION(arg,name);count++;assert(got==error);assert(memcmp(&iface,&want,sizeof iface)==0);assert(memcmp(&context,&old_context,sizeof context)==0);assert(memcmp(source,old_source,sizeof source)==0);
}
int main(void){
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=CAP+2;n++)for(unsigned variant=0;variant<4;variant++)check(seed,n,variant,-1,0,0);
 for(unsigned k=0;k<CAP+2;k++)for(unsigned value=0;value<256;value++)check(17,CAP+2,0,(int)k,value,0);
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<=OTHER_CAP;n++)check(seed,n,0,-1,0,1);
 NetContext fresh;NetInterface iface,unused;iface.netContext=&fresh;char_t small[2]={'Z',0};assert(FUNCTION(&iface,small)==NO_ERROR);count++;assert(iface.FIELD[0]=='Z' && iface.FIELD[1]==0);
 assert(FUNCTION(&unused,NULL)==ERROR_INVALID_PARAMETER);count++;
 assert(FUNCTION(NULL,small+2)==ERROR_INVALID_PARAMETER);count++;
 char_t long_name[CAP+3];for(unsigned k=0;k<CAP+2;k++)long_name[k]='X';long_name[CAP+2]=0;assert(FUNCTION(&unused+1,long_name)==ERROR_INVALID_LENGTH);count++;
 assert(count==EXPECTED);printf("actual_calls=%lu; all byte values, lengths0..capacity+2, NULL and unreadable-interface error paths, every NUL position, same-container disjoint source, fresh target, complete interface/context/source frames\n",count);
}
'''
 for key,value in [('OTHER_CAP',str(othercap)),('EXPECTED',str(expected)),('FUNCTION',fn),('FIELD',field),('OTHER',other),('CAP',str(cap))]:text=text.replace(key,value)
 control.write_text(text);extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);cmd=shlex.split(native.read_text());cmd.remove('-fsyntax-only');cmd[-1]=str(control);cmd+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')]
 try:v.command_run(cmd,w,'compile');v.command_run([str(w/'control')],w,'run')
 finally:
  after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);v.write_json(w/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;result={'function':fn,'actual_calls':int(m[1]),'scope':'Actual no-RTOS locks; all byte values and exact lengths through capacity+2; full object/source frames, same-container source, early NULL/length errors and fresh outputs.'};v.write_json(w/'result.json',result);results.append(result);print(fn,text,flush=True)
v.write_json(out/'result.json',results)
