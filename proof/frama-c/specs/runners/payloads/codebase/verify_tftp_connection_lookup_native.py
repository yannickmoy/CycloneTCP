"""Exercise actual TFTP connection lookup and actual dual-stack address comparison."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'tftp__tftp_server_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "tftp/tftp_server_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(TFTP_SERVER_MAX_CONNECTIONS==2 && IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED,"Default two-slot dual-stack table");
typedef struct {uint64_t before[2];TftpServerContext context;uint64_t after[2];} Embedded;
static Embedded object,snapshot;static NetInterface interfaces[2];static unsigned long regular,guarded,aliases,readonly_calls,partial,helpers;
static int equal(const IpAddr *a,const IpAddr *b){if(a->length!=b->length)return 0;if(a->length==0)return 1;if(a->length==4)return a->ipv4Addr==b->ipv4Addr;if(a->length!=16)return 0;for(unsigned i=0;i<16;i++)if(a->ipv6Addr.b[i]!=b->ipv6Addr.b[i])return 0;return 1;}
static TftpClientConnection *oracle(TftpServerContext *c,NetInterface *iface,const IpAddr *q,uint16_t port){for(unsigned i=0;i<2;i++)if(c->connection[i].state!=TFTP_STATE_CLOSED && c->connection[i].interface==iface && equal(&c->connection[i].clientIpAddr,q) && c->connection[i].clientPort==port)return &c->connection[i];return NULL;}
static void check(NetInterface *iface,const IpAddr *q,uint16_t port,unsigned category){TftpClientConnection *want=oracle(&object.context,iface,q,port);memcpy(&snapshot,&object,sizeof object);IpAddr old;if(q)memcpy(&old,q,sizeof old);assert(tftpServerFindConnection(&object.context,iface,q,port)==want);assert(!memcmp(&object,&snapshot,sizeof object));if(q)assert(!memcmp(q,&old,sizeof old));if(category==0)regular++;else if(category==1)guarded++;else aliases++;}
static void set_addr(IpAddr *a,size_t length,unsigned seed){memset(a,0xCC,sizeof *a);a->length=length;if(length==4)a->ipv4Addr=(seed<<16)|seed;if(length==16)for(unsigned j=0;j<16;j++)a->ipv6Addr.b[j]=(uint8_t)(seed+j*17);}
static const TftpServerContext readonly_context={.connection={{.state=TFTP_STATE_CLOSED},{.state=TFTP_STATE_CLOSED}}};
int main(void){
 const size_t lengths[]={0,4,16,1,SIZE_MAX};
 for(uint32_t s=0;s<65536;s++){
  IpAddr query;set_addr(&query,lengths[s%5],s);memset(&object,s&255,sizeof object);
  for(unsigned j=0;j<2;j++){object.context.connection[j].state=TFTP_STATE_CLOSED;object.context.connection[j].interface=NULL;set_addr(&object.context.connection[j].clientIpAddr,query.length,s);object.context.connection[j].clientPort=(uint16_t)s;}
  check(NULL,NULL,(uint16_t)s,1);
  for(unsigned mask=0;mask<4;mask++){
   for(unsigned j=0;j<2;j++){object.context.connection[j].state=(mask&(1U<<j))?TFTP_STATE_READING:TFTP_STATE_CLOSED;object.context.connection[j].interface=&interfaces[0];object.context.connection[j].clientPort=(uint16_t)s;}
   check(&interfaces[0],&query,(uint16_t)s,0);check(&interfaces[1],NULL,(uint16_t)s,1);
   object.context.connection[0].clientPort=(uint16_t)(s+1);check(&interfaces[0],&query,(uint16_t)s,0);
  }
  object.context.connection[0].state=(TftpConnectionState)((s<<16)|s);object.context.connection[1].state=TFTP_STATE_WRITING;
  object.context.connection[0].clientPort=(uint16_t)s;check(&interfaces[0],&object.context.connection[1].clientIpAddr,(uint16_t)s,2);
  assert(ipCompAddr(&query,&object.context.connection[1].clientIpAddr)==equal(&query,&object.context.connection[1].clientIpAddr));helpers++;
  if(query.length==16)query.ipv6Addr.b[s%16]^=1;else if(query.length==4)query.ipv4Addr^=1;else query.length=2;
  check(&interfaces[0],&query,(uint16_t)s,0);assert(ipCompAddr(&query,&object.context.connection[1].clientIpAddr)==equal(&query,&object.context.connection[1].clientIpAddr));helpers++;
  assert(tftpServerFindConnection((TftpServerContext*)&readonly_context,NULL,NULL,(uint16_t)s)==NULL);readonly_calls++;
 }
 TftpServerContext c;c.connection[0].state=TFTP_STATE_CLOSED;c.connection[1].state=TFTP_STATE_CLOSED;assert(tftpServerFindConnection(&c,NULL,NULL,0)==NULL);partial++;
 c.connection[0].state=TFTP_STATE_READING;c.connection[0].interface=&interfaces[0];assert(tftpServerFindConnection(&c,NULL,NULL,0)==NULL);partial++;
 IpAddr q;q.length=4;q.ipv4Addr=123;c.connection[0].clientIpAddr.length=4;c.connection[0].clientIpAddr.ipv4Addr=123;c.connection[0].clientPort=65535;assert(tftpServerFindConnection(&c,&interfaces[0],&q,65535)==&c.connection[0]);partial++;
 printf("regular=%lu; guarded=%lu; aliases=%lu; readonly=%lu; partial=%lu; helpers=%lu; actual lookup and actual address comparison, first matches, IPv4/IPv6/zero/invalid lengths and whole initialized frames passed\n",regular,guarded,aliases,readonly_calls,partial,helpers);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['tftp/tftp_server_misc.c','core/ip.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|guarded|aliases|readonly|partial|helpers)=(\d+);',s)};assert len(counts)==6;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
