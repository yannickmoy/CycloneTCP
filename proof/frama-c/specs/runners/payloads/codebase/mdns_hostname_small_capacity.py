"""Guard the final strcat under the supported eight-byte mDNS hostname configuration."""
import pathlib,sys,shlex,json,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
w=b/'out-mdns-hostname-next/small-capacity-first';w.mkdir();profile=b/'out-mdns-hostname-baseline/mdns__mdns_responder_misc.c';native=profile/'native-command.txt';src=w/'entry.c';src.write_text(r'''#include "core/net.h"
#include "mdns/mdns_responder.h"
#include "mdns/mdns_responder_misc.h"
#include <assert.h>
#include <string.h>
#include <stdlib.h>
#include <stdio.h>
static MdnsResponderContext c;
char *__real_strcat(char*,const char*);
char *__wrap_strcat(char *dst,const char*src){assert(dst==c.hostname);size_t need=strlen(dst)+strlen(src)+1;if(need>sizeof(c.hostname)){fprintf(stderr,"STRCAT_CAPACITY need=%zu capacity=%zu name=%s suffix=%s\n",need,sizeof(c.hostname),dst,src);abort();}return __real_strcat(dst,src);}
int main(int argc,char **argv){_Static_assert(MDNS_RESPONDER_SUPPORT==ENABLED&&MDNS_RESPONDER_MAX_HOSTNAME_LEN==8&&NET_MAX_HOSTNAME_LEN==24,"profile");if(argc>1&&!strcmp(argv[1],"safe")){strcpy(c.hostname,"A");mdnsResponderChangeHostname(&c);assert(!strcmp(c.hostname,"A2"));return 0;}strcpy(c.hostname,"ABCDEFGH");if(argc>1)strcat(c.hostname,"2");else mdnsResponderChangeHostname(&c);return 1;}
''');extra={src,native,profile/'config/net_config.h',pathlib.Path(__file__)};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(src.resolve());a+=['mdns/mdns_responder_misc.c','-DMDNS_RESPONDER_MAX_HOSTNAME_LEN=8','-O1','-g','-fno-inline','-fno-builtin-strcat','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-Wl,--wrap=strcat','-o',str((w/'guarded').resolve())];v.command_run(a,w,'compile',timeout=120);v.command_run([str((w/'guarded').resolve()),'safe'],w,'safe',timeout=30);results=[]
 for name,args in [('target',[]),('guard-control',['guard'])]:
  argv=[str((w/'guarded').resolve())]+args;v.write_json(w/(name+'-command.json'),argv);cp=subprocess.run(argv,capture_output=True,timeout=30);(w/(name+'.log')).write_bytes(cp.stdout+cp.stderr);assert cp.returncode==-6 and b'STRCAT_CAPACITY need=10 capacity=9 name=ABCDEFGH suffix=2' in cp.stderr;results.append({'name':name,'returncode':cp.returncode,'guard_intercepted_before_out_of_bounds_write':True})
 v.write_json(w/'result.json',{'configuration':'MDNS_RESPONDER_MAX_HOSTNAME_LEN=8; NET_MAX_HOSTNAME_LEN=24; mDNS enabled','safe_control_passed':True,'diagnostics':results,'instrumentation':'Typed linker strcat guard checks actual destination capacity and aborts before the out-of-bounds write. Original target body unchanged; default 32-byte configuration is tested separately.'});print('Small-capacity target and guard control stopped before a ten-byte write into nine-byte hostname; safe A to A2 control passed.',flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
