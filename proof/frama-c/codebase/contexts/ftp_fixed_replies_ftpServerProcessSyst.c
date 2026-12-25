#include "ftp/ftp_server_commands.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(FTP_SERVER_SUPPORT==ENABLED && sizeof(size_t)==8,"Reviewed enabled FTP profile");
_Static_assert(sizeof(((FtpClientConnection *)0)->response)>=19+1,"Reply fits configured buffer");
void proofEvaGeneratedEntry(void) {
 FtpClientConnection connection;
 ftpServerProcessSyst(&connection,NULL);
 /*@ assert reply_initialized: \initialized(connection.response+(0 .. 19)); */
 /*@ assert exact_reply: connection.response[0]==50 && connection.response[1]==49 && connection.response[2]==53 && connection.response[3]==32 && connection.response[4]==85 && connection.response[5]==78 && connection.response[6]==73 && connection.response[7]==88 && connection.response[8]==32 && connection.response[9]==84 && connection.response[10]==121 && connection.response[11]==112 && connection.response[12]==101 && connection.response[13]==58 && connection.response[14]==32 && connection.response[15]==76 && connection.response[16]==56 && connection.response[17]==13 && connection.response[18]==10 && connection.response[19]==0; */
 /*@ assert terminator: connection.response[19]==0; */
 /*@ assert suffix_unwritten: !\initialized(&connection.response[19+1]); */
 /*@ assert metadata_unwritten: !\initialized(&connection.responseLen) && !\initialized(&connection.responsePos); */
 /*@ assert context_unwritten: !\initialized(&connection.context); */
 size_t marker=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);
 connection.responseLen=marker;connection.responsePos=marker;
 char_t byte=(char_t)Frama_C_interval(-128,127);connection.response[19+1]=byte;
 ftpServerProcessSyst(&connection,connection.response);
 /*@ assert alias_reply: connection.response[0]==50 && connection.response[1]==49 && connection.response[2]==53 && connection.response[3]==32 && connection.response[4]==85 && connection.response[5]==78 && connection.response[6]==73 && connection.response[7]==88 && connection.response[8]==32 && connection.response[9]==84 && connection.response[10]==121 && connection.response[11]==112 && connection.response[12]==101 && connection.response[13]==58 && connection.response[14]==32 && connection.response[15]==76 && connection.response[16]==56 && connection.response[17]==13 && connection.response[18]==10 && connection.response[19]==0; */
 /*@ assert metadata_preserved: connection.responseLen==marker && connection.responsePos==marker; */
 /*@ assert suffix_preserved: connection.response[19+1]==byte; */
 char_t unwritten;
 ftpServerProcessSyst(&connection,&unwritten);
 /*@ assert param_unwritten: !\initialized(&unwritten); */
 ftpServerProcessSyst(&connection,&unwritten+1);
 /*@ assert one_past_returns: connection.response[19]==0; */
 const char_t readonly[]="ignored";
 ftpServerProcessSyst(&connection,(char_t *)readonly);
 /*@ assert readonly_preserved: readonly[0]=='i' && readonly[7]==0; */
}
