"""Exercise actual TFTP ACK transitions, guarded reads and overlapping packet fields."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'tftp__tftp_client_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "tftp/tftp_client_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(TftpAckPacket)==4 && sizeof(TftpClientState)==4 && (TftpClientState)UINT32_MAX>0,"Reviewed ACK layout and state domain");
typedef struct { uint64_t before[2];TftpClientContext context;uint64_t after[2]; } Embedded;
typedef union { TftpClientContext context;struct { uint8_t pad[offsetof(TftpClientContext,block)-offsetof(TftpAckPacket,block)];TftpAckPacket packet; } overlay; } BlockAlias;
typedef union { TftpClientContext context;struct { uint8_t pad[offsetof(TftpClientContext,serverTid)-offsetof(TftpAckPacket,block)];TftpAckPacket packet; } overlay; } TidAlias;
static Embedded object,expected;static BlockAlias block_alias,block_expected;static TidAlias tid_alias,tid_expected;static unsigned long regular,accepted,ignored,shorts,readonly_calls,aliases,partial,helpers;
static uint16_t wire(uint16_t value){return (uint16_t)(((uint32_t)(value%256)*256)+(value/256));}
static int oracle(TftpClientContext *want,uint16_t src,uint16_t received){
 if((want->state==TFTP_CLIENT_STATE_WRQ || ((want->state==TFTP_CLIENT_STATE_DATA || want->state==TFTP_CLIENT_STATE_LAST_DATA)&&src==want->serverTid)) && received==want->block){
  if(want->state==TFTP_CLIENT_STATE_WRQ)want->serverTid=src;
  want->state=want->state==TFTP_CLIENT_STATE_LAST_DATA?TFTP_CLIENT_STATE_COMPLETE:TFTP_CLIENT_STATE_ACK;want->outDataLen=0;return 1;
 }return 0;
}
static void check(uint32_t state,uint16_t src,uint16_t tid,uint16_t block,uint16_t received,size_t length,unsigned pattern){
 memset(&object,pattern&255,sizeof object);object.context.state=(TftpClientState)state;object.context.serverTid=tid;object.context.block=block;TftpAckPacket packet,before;memset(&packet,pattern>>8,sizeof packet);packet.block=wire(received);memcpy(&before,&packet,sizeof packet);memcpy(&expected,&object,sizeof object);int changed=oracle(&expected.context,src,received);
 tftpClientProcessAckPacket(&object.context,src,&packet,length);assert(!memcmp(&object,&expected,sizeof object));assert(!memcmp(&packet,&before,sizeof packet));regular++;accepted+=changed;ignored+=!changed;
}
static const TftpClientContext readonly_context={.state=TFTP_CLIENT_STATE_CLOSED};
int main(void){
 const uint32_t active[]={TFTP_CLIENT_STATE_WRQ,TFTP_CLIENT_STATE_DATA,TFTP_CLIENT_STATE_LAST_DATA};
 for(uint32_t sample=0;sample<65536;sample++){
  uint16_t port=(uint16_t)(sample^0xa55a),block=(uint16_t)sample;
  for(unsigned s=0;s<3;s++)for(unsigned cases=0;cases<4;cases++)check(active[s],port,(cases&1)?port:(uint16_t)(port+1),block,(cases&2)?block:(uint16_t)(block+1),(sample&1)?SIZE_MAX:4,sample+cases);
  uint32_t state=(sample<<16)|sample;check(state,port,port,block,block,4,sample);
  for(size_t length=0;length<4;length++){tftpClientProcessAckPacket(NULL,port,NULL,length);shorts++;}
  tftpClientProcessAckPacket((TftpClientContext*)&readonly_context,port,NULL,SIZE_MAX);assert(readonly_context.state==TFTP_CLIENT_STATE_CLOSED);readonly_calls++;
  memset(&block_alias,sample&255,sizeof block_alias);block_alias.context.state=TFTP_CLIENT_STATE_WRQ;block_alias.context.block=block;block_alias.context.serverTid=port;memcpy(&block_expected,&block_alias,sizeof block_alias);oracle(&block_expected.context,port,wire(block));tftpClientProcessAckPacket(&block_alias.context,port,&block_alias.overlay.packet,4);assert(!memcmp(&block_alias,&block_expected,sizeof block_alias));aliases++;
  memset(&tid_alias,sample&255,sizeof tid_alias);tid_alias.context.state=TFTP_CLIENT_STATE_WRQ;tid_alias.context.serverTid=block;tid_alias.context.block=wire(block);memcpy(&tid_expected,&tid_alias,sizeof tid_alias);oracle(&tid_expected.context,port,wire(block));tftpClientProcessAckPacket(&tid_alias.context,port,&tid_alias.overlay.packet,4);assert(!memcmp(&tid_alias,&tid_expected,sizeof tid_alias));aliases++;
  assert(swapInt16(block)==wire(block));helpers++;
 }
 TftpClientContext fresh;TftpAckPacket packet;
 fresh.state=TFTP_CLIENT_STATE_WRQ;fresh.block=42;packet.block=wire(42);tftpClientProcessAckPacket(&fresh,123,&packet,4);assert(fresh.state==TFTP_CLIENT_STATE_ACK && fresh.serverTid==123 && fresh.outDataLen==0);partial++;
 TftpClientContext inactive;inactive.state=TFTP_CLIENT_STATE_COMPLETE;tftpClientProcessAckPacket(&inactive,0,NULL,4);assert(inactive.state==TFTP_CLIENT_STATE_COMPLETE);partial++;
 TftpClientContext wrongPort;wrongPort.state=TFTP_CLIENT_STATE_DATA;wrongPort.serverTid=0;tftpClientProcessAckPacket(&wrongPort,1,NULL,4);assert(wrongPort.state==TFTP_CLIENT_STATE_DATA && wrongPort.serverTid==0);partial++;
 printf("regular=%lu; accepted=%lu; ignored=%lu; short=%lu; readonly=%lu; aliases=%lu; partial=%lu; helpers=%lu; actual bodies, all 16-bit block patterns, full-width state samples, null guarded inputs, union-backed packet aliases and whole-object frames passed\n",regular,accepted,ignored,shorts,readonly_calls,aliases,partial,helpers);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['tftp/tftp_client_misc.c',str(r.parent/'Common/cpu_endian.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|accepted|ignored|short|readonly|aliases|partial|helpers)=(\d+);',s)};assert len(counts)==8 and counts['regular']==counts['accepted']+counts['ignored'];counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
