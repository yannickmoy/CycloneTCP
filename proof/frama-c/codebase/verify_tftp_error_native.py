"""Exercise actual TFTP ERROR transitions and audit retained payload-tail reads."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'tftp__tftp_client_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "tftp/tftp_client_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(TftpErrorPacket)==4 && sizeof(TftpClientState)==4 && (TftpClientState)UINT32_MAX>0,"Reviewed ERROR layout and state domain");
typedef struct { uint64_t before[2];TftpClientContext context;uint64_t after[2]; } Embedded;
typedef union { TftpErrorPacket packet; unsigned char bytes[64]; } Packet;
typedef union { TftpClientContext context;TftpErrorPacket packet;unsigned char bytes[sizeof(TftpClientContext)]; } Alias;
static Embedded object,expected;static Alias alias,alias_expected;static Packet packet,packet_before;static unsigned long regular,accepted,ignored,shorts,readonly_calls,aliases,partial;
static int oracle(TftpClientContext *want,uint16_t src){
 if((want->state==TFTP_CLIENT_STATE_DATA || want->state==TFTP_CLIENT_STATE_ACK || want->state==TFTP_CLIENT_STATE_LAST_DATA) && src!=want->serverTid)return 0;
 want->state=TFTP_CLIENT_STATE_ERROR;return 1;
}
static void check(uint32_t state,uint16_t src,uint16_t tid,size_t length,unsigned pattern){
 memset(&object,pattern&255,sizeof object);object.context.state=(TftpClientState)state;object.context.serverTid=tid;memcpy(&expected,&object,sizeof object);int changed=oracle(&expected.context,src);
 memset(&packet,pattern>>8,sizeof packet);packet.bytes[length-1]=(pattern&1)?0:127;memcpy(&packet_before,&packet,sizeof packet);
 tftpClientProcessErrorPacket(&object.context,src,length<=5?NULL:&packet.packet,length);assert(!memcmp(&object,&expected,sizeof object));assert(!memcmp(&packet,&packet_before,sizeof packet));regular++;accepted+=changed;ignored+=!changed;
}
static const TftpClientContext readonly_context={.state=TFTP_CLIENT_STATE_DATA,.serverTid=123};
int main(int argc,char **argv){
 if(argc>1){TftpClientContext probe;probe.state=TFTP_CLIENT_STATE_CLOSED;tftpClientProcessErrorPacket(&probe,0,NULL,6);puts("tail_read_eliminated_by_native_compiler");return 0;}
 const uint32_t active[]={TFTP_CLIENT_STATE_DATA,TFTP_CLIENT_STATE_ACK,TFTP_CLIENT_STATE_LAST_DATA};const size_t lengths[]={4,5,6,8,64};
 for(uint32_t sample=0;sample<65536;sample++){
  uint16_t port=(uint16_t)sample;
  for(unsigned s=0;s<3;s++)for(unsigned cases=0;cases<2;cases++)check(active[s],port,cases?port:(uint16_t)(port+1),lengths[sample%5],sample+cases);
  for(unsigned s=0;s<8;s++)check(s,port,port,lengths[(sample+s)%5],sample);
  check((sample<<16)|sample,port,port,lengths[sample%5],sample);
  for(size_t length=0;length<4;length++){tftpClientProcessErrorPacket(NULL,port,NULL,length);shorts++;}
  tftpClientProcessErrorPacket((TftpClientContext*)&readonly_context,(uint16_t)(port==123?124:port),NULL,SIZE_MAX);assert(readonly_context.state==TFTP_CLIENT_STATE_DATA && readonly_context.serverTid==123);readonly_calls++;
  memset(&alias,sample&255,sizeof alias);alias.context.state=TFTP_CLIENT_STATE_CLOSED;memcpy(&alias_expected,&alias,sizeof alias);alias_expected.context.state=TFTP_CLIENT_STATE_ERROR;
  const size_t alias_length=offsetof(TftpClientContext,state)+sizeof alias.context.state;assert(alias_length>5 && alias_length<=sizeof alias);
  tftpClientProcessErrorPacket(&alias.context,port,&alias.packet,alias_length);assert(!memcmp(&alias,&alias_expected,sizeof alias));aliases++;
 }
 TftpClientContext fresh;fresh.state=TFTP_CLIENT_STATE_CLOSED;tftpClientProcessErrorPacket(&fresh,0,NULL,4);assert(fresh.state==TFTP_CLIENT_STATE_ERROR);partial++;
 TftpClientContext wrongPort;wrongPort.state=TFTP_CLIENT_STATE_ACK;wrongPort.serverTid=0;tftpClientProcessErrorPacket(&wrongPort,1,NULL,SIZE_MAX);assert(wrongPort.state==TFTP_CLIENT_STATE_ACK && wrongPort.serverTid==0);partial++;
 TftpClientContext tail;Packet storage;tail.state=TFTP_CLIENT_STATE_LAST_DATA;tail.serverTid=123;storage.bytes[63]=0;tftpClientProcessErrorPacket(&tail,123,&storage.packet,64);assert(tail.state==TFTP_CLIENT_STATE_ERROR && tail.serverTid==123);partial++;
 printf("regular=%lu; accepted=%lu; ignored=%lu; short=%lu; readonly=%lu; aliases=%lu; partial=%lu; actual handler, full-width state samples, all 16-bit ports, short NULL inputs, readonly rejected inputs, partial fields and whole-object frames passed\n",regular,accepted,ignored,shorts,readonly_calls,aliases,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['tftp/tftp_client_misc.c','-O0','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|accepted|ignored|short|readonly|aliases|partial)=(\d+);',s)};assert len(counts)==7 and counts['regular']==counts['accepted']+counts['ignored'];counts.update(actual_source_bodies=True,omitted_definitions=[])
 q=subprocess.run([str(w/'control'),'--tail-read-probe'],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(w/'tail-read-probe.log').write_text(q.stdout);counts['tail_probe_returncode']=q.returncode;counts['tail_read_retained']=q.returncode!=0 and ('AddressSanitizer' in q.stdout or 'runtime error:' in q.stdout);assert counts['tail_read_retained'] or (q.returncode==0 and 'tail_read_eliminated' in q.stdout)
 (w/'handler-assembly.txt').write_text(subprocess.check_output(['objdump','-dr','--disassemble=tftpClientProcessErrorPacket',str(w/'control')],text=True));v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
