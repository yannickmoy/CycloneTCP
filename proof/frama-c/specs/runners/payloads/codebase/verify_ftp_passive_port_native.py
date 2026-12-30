"""Native checks of FTP port selection, helper delegation, frames and byte-overlapping contexts."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'ftp__ftp_server_commands.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "ftp/ftp_server.h"
#include "ftp/ftp_server_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(FTP_SERVER_SUPPORT==ENABLED && FTP_SERVER_TLS_SUPPORT==ENABLED,"Reviewed profile");
static FtpServerContext ftp,expected_ftp;
static NetContext net,expected_net;
static unsigned long calls;
static void check(uint16_t current,uint16_t lo,uint16_t hi,int32_t running,uint32_t entropy,unsigned seed){
 memset(&net,seed,sizeof net);net.running=running;net.entropy=entropy;
 memset(&ftp,seed+1,sizeof ftp);ftp.netContext=&net;ftp.passivePort=current;ftp.passivePortMin=lo;ftp.passivePortMax=hi;
 memcpy(&expected_ftp,&ftp,sizeof ftp);memcpy(&expected_net,&net,sizeof net);
 uint32_t port=current;if(current<lo || current>hi)port=netGetRandRange(&expected_net,lo,hi);
 expected_ftp.passivePort=port<hi?port+1:lo;
 uint16_t actual=ftpServerGetPassivePort(&ftp);calls++;
 assert(actual==port && !memcmp(&ftp,&expected_ftp,sizeof ftp) && !memcmp(&net,&expected_net,sizeof net));
 if(lo<=hi)assert(lo<=actual && actual<=hi);else assert(actual==lo);
}
static void overlap(unsigned seed){
 size_t base=(offsetof(NetContext,randState)+_Alignof(FtpServerContext)-1)/_Alignof(FtpServerContext)*_Alignof(FtpServerContext);
 assert(base+offsetof(FtpServerContext,passivePortMax)+sizeof(uint16_t)<=offsetof(NetContext,randState)+36);
 assert(base+offsetof(FtpServerContext,passivePort)>=offsetof(NetContext,randState)+36);
 size_t size=base+sizeof(FtpServerContext);if(size<sizeof(NetContext))size=sizeof(NetContext);
 unsigned char *a=malloc(size),*expected=malloc(size);assert(a && expected);memset(a,seed,size);
 NetContext *n=(NetContext *)a;FtpServerContext *f=(FtpServerContext *)(a+base);n->running=-17;n->entropy=seed*65537U;f->netContext=n;f->passivePortMin=100;f->passivePortMax=200;f->passivePort=0;
 memcpy(expected,a,size);NetContext *en=(NetContext *)expected;FtpServerContext *ef=(FtpServerContext *)(expected+base);
 /* The copied pointer bytes are preserved as state; the oracle passes en directly. */
 uint32_t port=netGetRandRange(en,100,200);ef->passivePort=port<ef->passivePortMax?port+1:ef->passivePortMin;
 uint16_t actual=ftpServerGetPassivePort(f);calls++;assert(actual==port && 100<=actual && actual<=200 && !memcmp(a,expected,size));free(expected);free(a);
}
int main(void){
 const int32_t flags[]={0,1,-1,INT32_MIN,INT32_MAX};
 for(uint32_t port=0;port<=UINT16_MAX;port++){
  uint32_t pattern=port*65537U;int32_t flag=flags[port%5];
  check(port,0,UINT16_MAX,flag,pattern,port);
  check(port,port,port,flag,~pattern,port);
  check(port,UINT16_MAX,0,flag,pattern,port);
  check(port,10000,50000,flag,~pattern,port);
 }
 const uint16_t edges[]={0,1,2,99,100,32767,65534,65535};
 for(unsigned a=0;a<8;a++)for(unsigned l=0;l<8;l++)for(unsigned h=0;h<8;h++)for(unsigned f=0;f<5;f++)for(unsigned s=0;s<4;s++)check(edges[a],edges[l],edges[h],flags[f],UINT32_MAX-s,85*s);
 for(unsigned s=0;s<256;s++)overlap(s);
 static const NetContext readonly={.running=-17};ftp.netContext=(NetContext *)&readonly;ftp.passivePort=0;ftp.passivePortMin=5;ftp.passivePortMax=5;assert(ftpServerGetPassivePort(&ftp)==5 && ftp.passivePort==5);calls++;
 ftp.passivePort=0;ftp.passivePortMin=12;ftp.passivePortMax=10;assert(ftpServerGetPassivePort(&ftp)==12 && ftp.passivePort==12);calls++;
 FtpServerContext partial;partial.passivePort=1;partial.passivePortMin=0;partial.passivePortMax=2;assert(ftpServerGetPassivePort(&partial)==1 && partial.passivePort==2);calls++;
 assert(calls==272643UL);printf("actual_calls=%lu; every current port, boundary bounds, increment/wrap, exact helper delegation and frames, readonly fallback contexts, unread context pointers and256 byte-overlapping contexts passed\n",calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['ftp/ftp_server_misc.c','core/net.c','core/net_misc.c','../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');assert 'actual_calls=272643;' in (w/'run.log').read_text();v.write_json(w/'result.json',{'actual_calls':272643,'scope':'Original FTP and actual existing range/state/lock bodies. Function delegation and integer bounds/frames, not an independent generator implementation or any randomness-quality claim. Includes256 allocated contexts whose state bytes overlap FTP context pointer/bounds, preserving sequential rereads after helper writes.'});print((w/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
