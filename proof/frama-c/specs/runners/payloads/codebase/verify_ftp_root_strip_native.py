"""ASan/UBSan checks of both actual FTP length-based root-stripping helpers."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();items=json.load((b/'ftp-root-strip-contexts.json').open());extra={run/'run-inputs.json',pathlib.Path(__file__).resolve()};prepared=[]
template=r'''#include "ftp/ftp_server_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(FTP_SERVER_MAX_ROOT_DIR_LEN==63 && sizeof(size_t)==8,"Reviewed root capacity and size_t layout");
int main(void){
 TYPE ctx,before;char path[256],p_before[256];unsigned long calls=0;
 const size_t lengths[]={0,1,2,3,7,63,64,127,255};
 for(unsigned byte=1;byte<256;byte++)for(size_t n=0;n<=63;n++)for(unsigned j=0;j<9;j++){
  size_t m=lengths[j];memset(&ctx,byte,sizeof ctx);memset(path,(byte%255)+1,sizeof path);
  memset(ctx.rootDir,byte,n);ctx.rootDir[n]=0;path[m]=0;
  memcpy(&before,&ctx,sizeof ctx);memcpy(p_before,path,sizeof path);
  const char *result=FUNCTION(&ctx,path);calls++;
  if(n<=1)assert(result==path);else if(n<m)assert(result==path+n);else assert(result[0]=='/' && result[1]==0);
  assert(strlen(result)==(n<=1?m:n<m?m-n:1));
  assert(memcmp(&ctx,&before,sizeof ctx)==0 && memcmp(path,p_before,sizeof path)==0);
 }
 for(unsigned byte=1;byte<256;byte++)for(size_t n=0;n<=63;n++)for(size_t k=0;k<=n;k++){
  memset(&ctx,byte,sizeof ctx);memset(ctx.rootDir,byte,n);ctx.rootDir[n]=0;memcpy(&before,&ctx,sizeof ctx);
  const char *input=ctx.rootDir+k,*result=FUNCTION(&ctx,input);calls++;
  if(n<=1)assert(result==input);else assert(result[0]=='/' && result[1]==0);
  assert(memcmp(&ctx,&before,sizeof ctx)==0);
 }
 TYPE fresh;fresh.rootDir[0]=0;static const char readonly[]="xyz";
 assert(FUNCTION(&fresh,readonly)==readonly);calls++;
 fresh.rootDir[0]='a';fresh.rootDir[1]='b';fresh.rootDir[2]=0;
 assert(FUNCTION(&fresh,readonly)==readonly+2);calls++;
 assert(calls==677282UL);printf("actual_calls=%lu; every nonzero byte, all root lengths, nine path lengths, every root suffix alias, full source frames, unwritten context and read-only input passed\n",calls);
}
'''
for item in items:
 d=out/item['fn'];d.mkdir();profile=run/item['file'].replace('/','__');native=profile/'native-command.txt';control=d/'control.c';control.write_text(template.replace('TYPE',item['type']).replace('FUNCTION',item['fn']));extra|={native,control,profile/'config/net_config.h'};prepared.append((item,d,native,control))
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);results=[]
try:
 for item,d,native,control in prepared:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');text=(d/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==677282;results.append({'function':item['fn'],'actual_calls':int(m[1])});print(item['fn'],text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'actual_calls':sum(x['actual_calls'] for x in results),'functions':results,'inputs_unchanged':True,'scope':'Original two FTP functions under ASan/UBSan and host strlen. Each all 255 nonzero values, all root lengths 0..63, nine path lengths 0/1/2/3/7/63/64/127/255, every alias offset 0..root_length, complete input/context frames, two fresh/read-only calls. Deliberately nonmatching string prefixes retain actual length-based behavior. No claim of exhaustive size_t-length strings or path validation.'})
