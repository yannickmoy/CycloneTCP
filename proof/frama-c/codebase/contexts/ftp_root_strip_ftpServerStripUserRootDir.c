#include "ftp/ftp_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(FTP_SERVER_MAX_ROOT_DIR_LEN>=8 && sizeof(size_t)==8,"Reviewed root capacity and size_t layout");
void proofEvaGeneratedEntry(void) {
 FtpClientConnection ctx;char path[20];const char *result;
 ctx.rootDir[0]=0;path[0]=0;result=ftpServerStripUserRootDir(&ctx,path);
 /*@ assert empty_identity: result==path && result[0]==0; */
 /*@ assert root_tail_unwritten: !\initialized(&ctx.rootDir[1]); */
 ctx.rootDir[0]='/';ctx.rootDir[1]=0;path[0]='x';path[1]='y';path[2]='z';path[3]=0;
 result=ftpServerStripUserRootDir(&ctx,path);
 /*@ assert one_identity: result==path && result[0]=='x'; */
 ctx.rootDir[0]='a';ctx.rootDir[1]='b';ctx.rootDir[2]=0;
 result=ftpServerStripUserRootDir(&ctx,path);
 /*@ assert nonmatching_prefix_still_suffix: result==path+2 && result[0]=='z' && result[1]==0; */
 /*@ assert suffix_initialized: \initialized(result+(0 .. 1)); */
 path[2]=0;result=ftpServerStripUserRootDir(&ctx,path);
 /*@ assert equal_length_fallback: result[0]=='/' && result[1]==0; */
 path[0]=0;result=ftpServerStripUserRootDir(&ctx,path);
 /*@ assert shorter_path_fallback: result[0]=='/' && result[1]==0; */
 result=ftpServerStripUserRootDir(&ctx,ctx.rootDir);
 /*@ assert root_alias: result[0]=='/' && result[1]==0; */
 result=ftpServerStripUserRootDir(&ctx,ctx.rootDir+1);
 /*@ assert suffix_alias: result[0]=='/' && result[1]==0; */
 /*@ assert original_root: ctx.rootDir[0]=='a' && ctx.rootDir[1]=='b' && ctx.rootDir[2]==0; */
 ctx.rootDir[0]=(char)Frama_C_interval(0,255);
 ctx.rootDir[1]=(char)Frama_C_interval(0,255);
 ctx.rootDir[2]=(char)Frama_C_interval(0,255);
 ctx.rootDir[3]=(char)Frama_C_interval(0,255);
 ctx.rootDir[4]=(char)Frama_C_interval(0,255);
 ctx.rootDir[5]=(char)Frama_C_interval(0,255);
 ctx.rootDir[6]=(char)Frama_C_interval(0,255);
 ctx.rootDir[7]=(char)Frama_C_interval(0,255);
 ctx.rootDir[8]=0;
 path[0]=(char)Frama_C_interval(0,255);
 path[1]=(char)Frama_C_interval(0,255);
 path[2]=(char)Frama_C_interval(0,255);
 path[3]=(char)Frama_C_interval(0,255);
 path[4]=(char)Frama_C_interval(0,255);
 path[5]=(char)Frama_C_interval(0,255);
 path[6]=(char)Frama_C_interval(0,255);
 path[7]=(char)Frama_C_interval(0,255);
 path[8]=(char)Frama_C_interval(0,255);
 path[9]=(char)Frama_C_interval(0,255);
 path[10]=(char)Frama_C_interval(0,255);
 path[11]=(char)Frama_C_interval(0,255);
 path[12]=0;
 size_t n=osStrlen(ctx.rootDir),m=osStrlen(path);char old_root=ctx.rootDir[0],old_path=path[0];
 if(n<=1)result=ftpServerStripUserRootDir(&ctx,path);
 else if(n<m)result=ftpServerStripUserRootDir(&ctx,path);
 else result=ftpServerStripUserRootDir(&ctx,path);
 /*@ assert arbitrary_identity: n<=1 ==> result==path; */
 /*@ assert arbitrary_suffix: n>1 && n<m ==> result==path+n; */
 /*@ assert arbitrary_fallback: n>1 && n>=m ==> result[0]=='/' && result[1]==0; */
 /*@ assert returned_string: valid_read_string(result) && \initialized(result+(0 .. strlen(result))); */
 /*@ assert source_frame: ctx.rootDir[0]==old_root && path[0]==old_path && ctx.rootDir[8]==0 && path[12]==0; */
 /*@ assert unused_root_tail: !\initialized(&ctx.rootDir[9]); */
 /*@ assert unused_path_tail: !\initialized(&path[13]); */
 /*@ assert unrelated_interface: !\initialized(&ctx.interface); */
}
