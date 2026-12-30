"""ASan/UBSan checks of the actual FTP root predicate over bounded and string inputs."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ftp__ftp_server_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "ftp/ftp_server_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(FTP_SERVER_MAX_ROOT_DIR_LEN==63 && sizeof(size_t)==8,"Reviewed root capacity and size_t layout");
static unsigned long calls;
static int reference(const char *root,const char *path,size_t n){
 if(n==0)return 1;
 for(size_t k=0;k<n;k++)if(root[k]!=path[k])return 0;
 return path[n]==0 || path[n]=='/' || root[n-1]=='/';
}
static void check(FtpClientConnection *ctx,const char *path,size_t n,size_t extent){
 FtpClientConnection before;char copy[65];assert(extent<=sizeof copy);
 memcpy(&before,ctx,sizeof before);memcpy(copy,path,extent);
 int expected=reference(ctx->rootDir,path,n);assert(ftpServerIsPathInRootDir(ctx,path)==expected);calls++;
 assert(memcmp(&before,ctx,sizeof before)==0 && memcmp(copy,path,extent)==0);
}
int main(void){
 FtpClientConnection ctx;char path[65];unsigned char boundaries[]={0,'/','X',255};
 for(unsigned byte=1;byte<256;byte++)for(size_t n=0;n<=63;n++)for(unsigned mode=0;mode<4;mode++){
  memset(&ctx,byte,sizeof ctx);memset(ctx.rootDir,byte,n);ctx.rootDir[n]=0;
  memset(path,byte,sizeof path);path[n]=(char)boundaries[mode];check(&ctx,path,n,n+1);
 }
 const size_t lengths[]={1,2,63};
 for(unsigned byte=1;byte<256;byte++)for(unsigned j=0;j<3;j++)for(unsigned boundary=0;boundary<256;boundary++){
  size_t n=lengths[j];memset(&ctx,byte,sizeof ctx);memset(ctx.rootDir,byte,n);ctx.rootDir[n]=0;
  memset(path,byte,sizeof path);path[n]=(char)boundary;check(&ctx,path,n,n+1);
 }
 for(size_t n=1;n<=63;n++){
  char *bounded=malloc(n);assert(bounded);
  for(unsigned byte=1;byte<256;byte++)for(size_t k=0;k<n;k++)for(unsigned mode=0;mode<2;mode++){
   memset(&ctx,byte,sizeof ctx);memset(ctx.rootDir,byte,n);ctx.rootDir[n]=0;
   memset(bounded,byte,n);bounded[k]=mode?(char)(byte==255?1:byte+1):0;check(&ctx,bounded,n,n);
  }
  free(bounded);
 }
 for(unsigned byte=1;byte<256;byte++)for(size_t n=0;n<=63;n++)for(size_t k=0;k<=n;k++){
  memset(&ctx,byte,sizeof ctx);memset(ctx.rootDir,byte,n);ctx.rootDir[n]=0;
  check(&ctx,ctx.rootDir+k,n,n-k+1);
 }
 for(size_t n=1;n<=63;n++)for(size_t k=0;k<n;k++){
  char *short_path=malloc(k+1);assert(short_path);
  for(unsigned byte=1;byte<256;byte++){
   memset(&ctx,byte,sizeof ctx);memset(ctx.rootDir,byte,n);ctx.rootDir[n]=0;
   memset(short_path,byte,k);short_path[k]=0;check(&ctx,short_path,n,k+1);
  }
  free(short_path);
 }
 FtpClientConnection fresh;char unused[1];fresh.rootDir[0]=0;
 assert(ftpServerIsPathInRootDir(&fresh,unused+1)==TRUE);calls++;
 assert(ftpServerIsPathInRootDir(&fresh,unused)==TRUE);calls++;
 fresh.rootDir[0]='a';fresh.rootDir[1]='b';fresh.rootDir[2]='c';fresh.rootDir[3]=0;
 const char mismatch[3]={'X','b','c'};assert(ftpServerIsPathInRootDir(&fresh,mismatch)==FALSE);calls++;
 fresh.rootDir[1]='/';fresh.rootDir[2]=0;const char slash[3]={'a','/','X'};
 assert(ftpServerIsPathInRootDir(&fresh,slash)==TRUE);calls++;
 assert(calls==2333764UL);printf("actual_calls=%lu; boundary values, every root length/byte, exact-size mismatches and short strings, root suffix aliases, full frames and unread empty-root paths passed\n",calls);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==2333764;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Original predicate, host strlen/strncmp, ASan/UBSan. All root lengths 0..63 and nonzero byte values; all next-byte values at three lengths; first-difference/early-NUL at every offset in allocations exactly n bytes; all shorter terminated prefixes in allocations exactly k+1; every root suffix alias and complete source frames. Four fresh controls include one-past/unwritten path at zero root length. No filesystem/canonicalization theorem.'});print(text)
