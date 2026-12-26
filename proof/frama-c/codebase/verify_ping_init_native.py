"""Native initialization/frame checks with the original ping body and actual private default-context getter."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';unit=proof/'original-unit.c';control=w/'control.c';control.write_text('#include "'+str(unit)+'"\n'+r'''#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stddef.h>
static unsigned long calls;
static const NetContext readonly_context={0};
static void expected_bytes(unsigned char *bytes,NetContext *pointer){
 memset(bytes,0,sizeof(PingContext));systime_t timeout=PING_DEFAULT_TIMEOUT;
 memcpy(bytes+offsetof(PingContext,netContext),&pointer,sizeof pointer);
 memcpy(bytes+offsetof(PingContext,timeout),&timeout,sizeof timeout);
}
int main(void){
 NetContext ctx;unsigned char original_context[sizeof ctx];
 struct {uint64_t prefix;PingContext output;uint64_t suffix;} frame;
 unsigned char expected_frame[sizeof frame];
 for(unsigned seed=0;seed<256;seed++){
  memset(&ctx,seed,sizeof ctx);memcpy(original_context,&ctx,sizeof ctx);
  NetContext *defaults[]={NULL,&ctx,(NetContext *)&readonly_context,(&ctx)+1};
  for(unsigned k=0;k<4;k++){
   memset(&frame,255-seed,sizeof frame);memcpy(expected_frame,&frame,sizeof frame);expected_bytes(expected_frame+offsetof(__typeof__(frame),output),defaults[k]);netDefaultContext=defaults[k];
   pingInit(&frame.output);calls++;
   assert(!memcmp(&frame,expected_frame,sizeof frame) && !memcmp(&ctx,original_context,sizeof ctx) && netDefaultContext==defaults[k]);
   pingInit(NULL);calls++;
   assert(!memcmp(&frame,expected_frame,sizeof frame) && !memcmp(&ctx,original_context,sizeof ctx) && netDefaultContext==defaults[k]);
  }
  /* Allocated storage permits output to reuse the region selected by the default pointer; no fields are read through that pointer. */
  void *allocation=malloc(sizeof(NetContext)+sizeof(PingContext));assert(allocation);memset(allocation,seed,sizeof(NetContext)+sizeof(PingContext));unsigned char *expected=malloc(sizeof(NetContext)+sizeof(PingContext));assert(expected);memcpy(expected,allocation,sizeof(NetContext)+sizeof(PingContext));netDefaultContext=(NetContext *)allocation;expected_bytes(expected,netDefaultContext);
  pingInit((PingContext *)allocation);calls++;
  assert(!memcmp(allocation,expected,sizeof(NetContext)+sizeof(PingContext)) && netDefaultContext==(NetContext *)allocation);netDefaultContext=NULL;free(expected);free(allocation);
 }
 /* A NULL argument must not evaluate even an indeterminate default-pointer representation. */
 unsigned char saved[sizeof netDefaultContext];memset(&netDefaultContext,0xA7,sizeof netDefaultContext);memcpy(saved,&netDefaultContext,sizeof saved);pingInit(NULL);calls++;assert(!memcmp(saved,&netDefaultContext,sizeof saved));netDefaultContext=NULL;
 assert(calls==2305UL);printf("actual_calls=%lu; all256 initial byte patterns, full frames, four default-pointer cases, allocated output/default aliases and NULL unread-state control passed\n",calls);
}
''');extra={src,unit,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');assert 'actual_calls=2305;' in (w/'run.log').read_text();v.write_json(w/'result.json',{'actual_calls':2305,'scope':'Original pingInit and private getter, libc memset,256 initial fill patterns, NULL/readonly/one-past/ordinary defaults, allocated default/output alias, entire output/context frames and NULL with unread pointer representation. Finite native evidence.'});print((w/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
