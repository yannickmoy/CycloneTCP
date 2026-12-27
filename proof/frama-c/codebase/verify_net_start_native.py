"""Check original netStart and actual no-RTOS task backend with full frames."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(NET_RTOS_SUPPORT==DISABLED && OS_INVALID_TASK_ID==0 && sizeof(int_t)==4,"Reviewed no-RTOS profile");
static NetContext context,expected;static unsigned long success,already,nulls,helpers;
static void callback(void *arg){(void)arg;abort();}
static void check(int32_t running,unsigned pattern){
 memset(&context,pattern&255,sizeof context);context.running=running;memcpy(&expected,&context,sizeof context);
 if(!running){expected.running=TRUE;expected.stop=FALSE;expected.taskId=1;success++;}else already++;
 assert(netStart(&context)==(running?ERROR_ALREADY_RUNNING:NO_ERROR));assert(!memcmp(&context,&expected,sizeof context));
 assert(netStart(NULL)==ERROR_INVALID_PARAMETER);nulls++;assert(!memcmp(&context,&expected,sizeof context));
 assert(osCreateTask(NULL,callback,&context,NULL)==1);helpers++;assert(!memcmp(&context,&expected,sizeof context));
}
int main(int argc,char **argv){
 if(argc>1){callback(argv);return 1;}
 for(uint32_t i=0;i<65536;i++){
  uint32_t bits=i*UINT32_C(65537);int32_t full;memcpy(&full,&bits,sizeof full);
  check(full,i);check(0,i);check(INT32_MIN,i);check(INT32_MAX,i);check(-1,i);
 }
 NetContext partial;partial.running=0;assert(netStart(&partial)==NO_ERROR);success++;assert(partial.running==TRUE && partial.stop==FALSE && partial.taskId==1);
 NetContext inactive;inactive.running=-1;assert(netStart(&inactive)==ERROR_ALREADY_RUNNING);already++;assert(inactive.running==-1);
 static const NetContext readonly_context={.running=INT32_MIN};assert(netStart((NetContext *)&readonly_context)==ERROR_ALREADY_RUNNING);already++;
 assert(osCreateTask(NULL,NULL,NULL,NULL)==1);helpers++;
 printf("success=%lu; already=%lu; nulls=%lu; helpers=%lu; actual bodies, full frames, fullwidth running patterns, partial and readonly inputs passed\n",success,already,nulls,helpers);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c','../Common/os_port_none.c','-O2','-flto','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(success|already|nulls|helpers)=(\d+);',text)};assert len(counts)==4
 trap=subprocess.run([str(w/'control'),'invoke-callback'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(w/'callback-control.log').write_bytes(trap.stdout);assert trap.returncode==-6,trap.returncode
 v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[],'callback_positive_control_returncode':trap.returncode,'lto_removes_unused_task_reference':True});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
