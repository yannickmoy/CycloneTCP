"""Exercise actual TFTP DATA transitions with an explicit trap for excluded socket transmission."""
import argparse,pathlib,json,sys,shlex,re,subprocess,signal
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'tftp__tftp_client_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "tftp/tftp_client_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(TftpDataPacket)==4 && sizeof(TftpClientState)==4 && (TftpClientState)UINT32_MAX>0,"Reviewed DATA layout/state domain");
typedef struct {uint64_t before[2];TftpClientContext context;uint64_t after[2];} Embedded;
typedef union {TftpClientContext context;struct {uint8_t prefix[offsetof(TftpClientContext,block)-2];TftpDataPacket packet;} overlay;} BlockAlias;
typedef union {TftpClientContext context;struct {uint8_t prefix[offsetof(TftpClientContext,serverTid)-2];TftpDataPacket packet;} overlay;} TidAlias;
_Static_assert(offsetof(BlockAlias,overlay.packet.block)==offsetof(TftpClientContext,block) && offsetof(TidAlias,overlay.packet.block)==offsetof(TftpClientContext,serverTid),"Declared uint16 overlap layouts");
static Embedded object,expected;static BlockAlias ba,be;static TidAlias ta,te;static unsigned long regular,accepted,ignored,shorts,readonly_calls,aliases,partial,helpers;
error_t socketSendTo(Socket *s,const IpAddr *a,uint16_t p,const void *d,size_t n,size_t *written,uint_t flags){(void)s;(void)a;(void)p;(void)d;(void)n;(void)written;(void)flags;fputs("excluded socketSendTo reached\n",stderr);abort();}
static uint16_t host(uint16_t raw){return (uint16_t)((raw%256)*256+raw/256);}
static int oracle(TftpClientContext *c,uint16_t port,uint16_t raw,size_t n){
 if(n<4)return 0;
 if(c->state==TFTP_CLIENT_STATE_RRQ){if(host(raw)!=c->block)return 0;c->serverTid=port;}
 else if(c->state==TFTP_CLIENT_STATE_ACK){if(port!=c->serverTid)return 0;assert(host(raw)==c->block);}
 else return 0;
 c->state=TFTP_CLIENT_STATE_DATA;c->inDataLen=n-4;c->inDataPos=0;return 1;
}
static void check(uint32_t state,uint16_t port,uint16_t tid,uint16_t block,uint16_t raw,size_t n,unsigned pattern){
 memset(&object,pattern&255,sizeof object);object.context.state=(TftpClientState)state;object.context.serverTid=tid;object.context.block=block;memcpy(&expected,&object,sizeof object);int changed=oracle(&expected.context,port,raw,n);TftpDataPacket packet;packet.block=raw;
 int reads=state==TFTP_CLIENT_STATE_RRQ || (state==TFTP_CLIENT_STATE_ACK && port==tid);
 tftpClientProcessDataPacket(&object.context,port,reads?&packet:NULL,n);assert(!memcmp(&object,&expected,sizeof object));assert(packet.block==raw);regular++;accepted+=changed;ignored+=!changed;
}
static const TftpClientContext readonly_context={.state=TFTP_CLIENT_STATE_ACK,.serverTid=123};
int main(int argc,char **argv){
 if(argc>1){TftpClientContext c;TftpDataPacket p;c.state=TFTP_CLIENT_STATE_ACK;c.serverTid=123;c.block=18;c.socket=NULL;c.outPacketLen=0;p.block=0x1100;tftpClientProcessDataPacket(&c,123,&p,4);return 1;}(void)argv;
 const size_t lengths[]={4,5,516,SIZE_MAX};
 for(uint32_t s=0;s<65536;s++){
  uint16_t raw=s,block=host(raw),port=(uint16_t)(s+1);assert(swapInt16(raw)==block);helpers++;size_t n=lengths[s%4];
  check(TFTP_CLIENT_STATE_RRQ,port,0,block,raw,n,s);check(TFTP_CLIENT_STATE_RRQ,port,0,(uint16_t)(block+1),raw,n,s);
  check(TFTP_CLIENT_STATE_ACK,port,port,block,raw,n,s);check(TFTP_CLIENT_STATE_ACK,port,(uint16_t)(port+1),block,raw,n,s);
  for(uint32_t state=0;state<8;state++)check(state,port,port,block,raw,n,s);check((s<<16)|s,port,port,block,raw,n,s);
  for(size_t n=0;n<4;n++){tftpClientProcessDataPacket(NULL,port,NULL,n);shorts++;}
  tftpClientProcessDataPacket((TftpClientContext*)&readonly_context,port==123?124:port,NULL,SIZE_MAX);readonly_calls++;
  memset(&ba,s&255,sizeof ba);ba.context.state=TFTP_CLIENT_STATE_RRQ;ba.context.block=raw;memcpy(&be,&ba,sizeof ba);oracle(&be.context,port,raw,n);tftpClientProcessDataPacket(&ba.context,port,&ba.overlay.packet,n);assert(!memcmp(&ba,&be,sizeof ba));aliases++;
  memset(&ta,s&255,sizeof ta);ta.context.state=TFTP_CLIENT_STATE_RRQ;ta.context.serverTid=raw;ta.context.block=block;memcpy(&te,&ta,sizeof ta);oracle(&te.context,port,raw,n);tftpClientProcessDataPacket(&ta.context,port,&ta.overlay.packet,n);assert(!memcmp(&ta,&te,sizeof ta));aliases++;
 }
 TftpClientContext c;TftpDataPacket p;c.state=TFTP_CLIENT_STATE_RRQ;c.block=17;p.block=0x1100;tftpClientProcessDataPacket(&c,123,&p,SIZE_MAX);assert(c.state==TFTP_CLIENT_STATE_DATA && c.serverTid==123 && c.inDataLen==SIZE_MAX-4 && c.inDataPos==0);partial++;
 TftpClientContext a;a.state=TFTP_CLIENT_STATE_ACK;a.serverTid=123;a.block=17;tftpClientProcessDataPacket(&a,123,&p,4);assert(a.state==TFTP_CLIENT_STATE_DATA && a.serverTid==123 && a.inDataLen==0 && a.inDataPos==0);partial++;
 TftpClientContext wrong;wrong.state=TFTP_CLIENT_STATE_ACK;wrong.serverTid=123;tftpClientProcessDataPacket(&wrong,124,NULL,SIZE_MAX);assert(wrong.state==TFTP_CLIENT_STATE_ACK && wrong.serverTid==123);partial++;
 printf("regular=%lu; accepted=%lu; ignored=%lu; short=%lu; readonly=%lu; aliases=%lu; partial=%lu; helpers=%lu; actual handler/endian helper, excluded-network trap, readonly/partial fields, declared shared uint16 layouts and whole initialized frames passed\n",regular,accepted,ignored,shorts,readonly_calls,aliases,partial,helpers);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['tftp/tftp_client_misc.c',str(r.parent/'Common/cpu_endian.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|accepted|ignored|short|readonly|aliases|partial|helpers)=(\d+);',s)};assert len(counts)==8 and counts['regular']==counts['accepted']+counts['ignored'];counts.update(actual_handler_and_endian_helper=True,network_function_replaced_by_abort_trap='socketSendTo',omitted_definitions=[])
 q=subprocess.run([str(w/'control'),'--retransmission-probe'],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(w/'retransmission-probe.log').write_text(q.stdout);assert q.returncode==-signal.SIGABRT and 'excluded socketSendTo reached' in q.stdout;counts['retransmission_probe_returncode']=q.returncode;v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
