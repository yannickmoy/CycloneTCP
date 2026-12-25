#include "ftp/ftp_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(FTP_SERVER_MAX_ROOT_DIR_LEN>=8 && sizeof(size_t)==8,"Reviewed root capacity and size_t layout");
void proofEvaGeneratedEntry(void) {
 FtpClientConnection ctx;char unused[1];bool_t result;
 ctx.rootDir[0]=0;result=ftpServerIsPathInRootDir(&ctx,unused+1);
 /*@ assert empty_one_past: result==TRUE; */
 result=ftpServerIsPathInRootDir(&ctx,unused);
 /*@ assert empty_unwritten: result==TRUE && !\initialized(&unused[0]); */
 /*@ assert root_tail_unwritten: !\initialized(&ctx.rootDir[1]); */
 ctx.rootDir[0]='a';ctx.rootDir[1]='b';ctx.rootDir[2]='c';ctx.rootDir[3]=0;
 char short_empty[1]={0};result=ftpServerIsPathInRootDir(&ctx,short_empty);
 /*@ assert short_empty_mismatch: result==FALSE; */
 char short_prefix[2]={'a',0};result=ftpServerIsPathInRootDir(&ctx,short_prefix);
 /*@ assert short_prefix_mismatch: result==FALSE; */
 char mismatch[3]={'X','b','c'};result=ftpServerIsPathInRootDir(&ctx,mismatch);
 /*@ assert bounded_nonstring_mismatch: result==FALSE; */
 char path[5]={'a','b','c',0};
 result=ftpServerIsPathInRootDir(&ctx,path);
 /*@ assert exact_root: result==TRUE; */
 path[3]='/';result=ftpServerIsPathInRootDir(&ctx,path);
 /*@ assert slash_boundary: result==TRUE; */
 path[3]='X';result=ftpServerIsPathInRootDir(&ctx,path);
 /*@ assert bad_boundary: result==FALSE; */
 ctx.rootDir[2]='/';path[2]='/';result=ftpServerIsPathInRootDir(&ctx,path);
 /*@ assert root_ends_slash: result==TRUE; */
 result=ftpServerIsPathInRootDir(&ctx,ctx.rootDir);
 /*@ assert self_alias: result==TRUE; */
 result=ftpServerIsPathInRootDir(&ctx,ctx.rootDir+1);
 /*@ assert suffix_alias: result==FALSE; */
 uint8_t byte=Frama_C_interval(0,255);ctx.rootDir[0]='a';ctx.rootDir[1]=0;
 char boundary[2]={'a',(char)byte};result=ftpServerIsPathInRootDir(&ctx,boundary);
 /*@ assert arbitrary_boundary: result==(byte==0 || byte=='/'); */
 /*@ assert boundary_frame: boundary[0]=='a' && (uint8_t)boundary[1]==byte && ctx.rootDir[0]=='a' && ctx.rootDir[1]==0; */
 /*@ assert unrelated_interface: !\initialized(&ctx.interface); */
 /*@ assert unused_root_tail: !\initialized(&ctx.rootDir[4]); */
}
