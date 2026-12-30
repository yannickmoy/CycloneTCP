"""ASan/UBSan address getters against bounded parent traversal and full-frame copy oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c'
control.write_text(r'''#include "core/net.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
_Static_assert(sizeof(MacAddr)==6 && sizeof(Eui64)==8,"Reviewed address sizes");
static unsigned long count[2];
static const NetContext readonly_context;
static unsigned logical(NetInterface *nodes,unsigned root,unsigned bound){
 unsigned current=root;for(unsigned i=0;i<bound;i++){unsigned nonzero=0;for(unsigned k=0;k<6;k++)nonzero|=nodes[current].macAddr.b[k];if(nonzero || !nodes[current].parent)break;current=(unsigned)(nodes[current].parent-nodes);}return current;
}
static void check(unsigned mode,unsigned graph,unsigned flags,unsigned bound,unsigned root,unsigned pattern,unsigned alias){
 NetContext ctx,oldctx;memset(&ctx,0x39,sizeof ctx);ctx.numInterfaces=bound;memcpy(&oldctx,&ctx,sizeof ctx);
 NetInterface nodes[3],want[3];memset(nodes,0xa7,sizeof nodes);unsigned links=graph;
 for(unsigned i=0;i<3;i++){nodes[i].netContext=&ctx;unsigned parent=links%4;links/=4;nodes[i].parent=parent==3?NULL:&nodes[parent];for(unsigned k=0;k<6;k++)nodes[i].macAddr.b[k]=0;if(flags&(1u<<i))nodes[i].macAddr.b[0]=(uint8_t)(1+(pattern+i)%255);for(unsigned k=0;k<8;k++)nodes[i].eui64.b[k]=(uint8_t)(pattern*17+i*31+k);}
 unsigned selected=logical(nodes,root,bound);size_t width=mode?8:6;union {MacAddr mac;Eui64 eui;unsigned char raw[8];} result;unsigned char expected[8];memset(&result,0x57,8);memset(expected,0x57,8);const void *source=mode?(const void *)&nodes[selected].eui64:(const void *)&nodes[selected].macAddr;memcpy(expected,source,width);memcpy(want,nodes,sizeof nodes);
 void *output=mode?(void *)&result.eui:(void *)&result.mac;if(alias){output=mode?(void *)&nodes[root].eui64:(void *)&nodes[root].macAddr;void *dest=mode?(void *)&want[root].eui64:(void *)&want[root].macAddr;memcpy(dest,expected,width);}
 error_t e=mode?netGetEui64(&nodes[root],output):netGetMacAddr(&nodes[root],output);count[mode]++;assert(e==NO_ERROR && !memcmp(nodes,want,sizeof nodes) && !memcmp(&ctx,&oldctx,sizeof ctx));if(!alias)assert(!memcmp(&result,expected,8));
}
int main(void){
 for(unsigned mode=0;mode<2;mode++)for(unsigned graph=0;graph<64;graph++)for(unsigned flags=0;flags<8;flags++)for(unsigned bound=0;bound<5;bound++)for(unsigned root=0;root<3;root++)for(unsigned pattern=0;pattern<16;pattern++)for(unsigned alias=0;alias<2;alias++)check(mode,graph,flags,bound,root,pattern,alias);
 for(unsigned mode=0;mode<2;mode++){
  NetInterface iface;size_t width=mode?8:6;union {MacAddr mac;Eui64 eui;unsigned char raw[8];} result;iface.netContext=(NetContext *)&readonly_context;
  for(unsigned bits=0;bits<65536;bits++){
   unsigned char *source=mode?iface.eui64.b:iface.macAddr.b;for(unsigned k=0;k<width;k++)source[k]=(uint8_t)((bits>>((k%2)*8))+k*37);memset(&result,0x5b,8);error_t e=mode?netGetEui64(&iface,&result.eui):netGetMacAddr(&iface,&result.mac);count[mode]++;assert(e==NO_ERROR && !memcmp(&result,source,width));for(unsigned k=width;k<8;k++)assert(result.raw[k]==0x5b);
  }
  NetContext *ctx=malloc(sizeof *ctx),*want=malloc(sizeof *want);assert(ctx && want);iface.netContext=ctx;
  for(unsigned byte=0;byte<256;byte++){
   memset(ctx,0x29,sizeof *ctx);ctx->numInterfaces=0;unsigned char *source=mode?iface.eui64.b:iface.macAddr.b;for(unsigned k=0;k<width;k++)source[k]=(uint8_t)(byte+k);memcpy(want,ctx,sizeof *ctx);memcpy(&want->numInterfaces,source,width);void *output=&ctx->numInterfaces;error_t e=mode?netGetEui64(&iface,output):netGetMacAddr(&iface,output);count[mode]++;assert(e==NO_ERROR && !memcmp(ctx,want,sizeof *ctx));
  }free(ctx);free(want);
 }
 NetInterface unused;MacAddr mac;Eui64 eui;
 assert(netGetMacAddr(NULL,NULL)==ERROR_INVALID_PARAMETER);count[0]++;
 assert(netGetMacAddr(NULL,&mac+1)==ERROR_INVALID_PARAMETER);count[0]++;
 assert(netGetMacAddr(&unused,NULL)==ERROR_INVALID_PARAMETER);count[0]++;
 assert(netGetMacAddr(&unused+1,NULL)==ERROR_INVALID_PARAMETER);count[0]++;
 assert(netGetMacAddr(NULL,(MacAddr *)&MAC_UNSPECIFIED_ADDR)==ERROR_INVALID_PARAMETER);count[0]++;
 assert(netGetEui64(NULL,NULL)==ERROR_INVALID_PARAMETER);count[1]++;
 assert(netGetEui64(NULL,&eui+1)==ERROR_INVALID_PARAMETER);count[1]++;
 assert(netGetEui64(&unused,NULL)==ERROR_INVALID_PARAMETER);count[1]++;
 assert(netGetEui64(&unused+1,NULL)==ERROR_INVALID_PARAMETER);count[1]++;
 assert(netGetEui64(NULL,(Eui64 *)&EUI64_UNSPECIFIED_ADDR)==ERROR_INVALID_PARAMETER);count[1]++;
 for(unsigned mode=0;mode<2;mode++){assert(count[mode]==311557);printf("mode=%u actual_calls=%lu\n",mode,count[mode]);}
}
''')
extra={src,control,pathlib.Path(__file__),profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','core/nic.c','core/ethernet.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();assert 'mode=0 actual_calls=311557' in text and 'mode=1 actual_calls=311557' in text;v.write_json(w/'result.json',{'actual_calls':623114,'per_function':{'netGetMacAddr':311557,'netGetEui64':311557},'scope':'Actual helpers, all64 three-node parent graphs including cycles, eight zero/nonzero masks, five bounds, three roots and16 byte patterns; disjoint and root-field output, all65536 source byte pairs with readonly zero-count context,256 output/context-count aliases per getter, complete frames and unused NULL/one-past/readonly-global arguments. Finite native evidence.'});print(text,flush=True)
