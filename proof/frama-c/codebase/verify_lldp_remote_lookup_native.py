"""Check LLDP remote lookup tuple selection and no-write frames."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'lldp__lldp_mgmt.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "lldp/lldp_mgmt.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
static unsigned calls;
static void check(LldpAgentContext *ctx,uint32_t time,uint_t port,uint32_t index) {
 LldpAgentContext oldContext;LldpNeighborEntry oldEntries[4],*expected=NULL;
 memcpy(&oldContext,ctx,sizeof oldContext);
 if(ctx->numNeighbors)memcpy(oldEntries,ctx->neighbors,ctx->numNeighbors*sizeof oldEntries[0]);
 for(unsigned j=ctx->numNeighbors;j>0;j--) {
  LldpNeighborEntry *e=&ctx->neighbors[j-1];
  if(e->rxInfo.length && e->timeMark==time && e->portIndex==port && e->index==index)expected=e;
 }
 assert(lldpMgmtFindRemoteTableEntry(ctx,time,port,index)==expected);calls++;
 assert(memcmp(ctx,&oldContext,sizeof oldContext)==0);
 if(ctx->numNeighbors)assert(memcmp(ctx->neighbors,oldEntries,ctx->numNeighbors*sizeof oldEntries[0])==0);
}
int main(void) {
 LldpAgentContext ctx;LldpNeighborEntry entries[4];
 memset(&ctx,0xa5,sizeof ctx);memset(entries,0x5a,sizeof entries);ctx.neighbors=entries;
 entries[0].rxInfo.length=0;
 entries[1].rxInfo.length=1;entries[1].timeMark=7;entries[1].portIndex=8;entries[1].index=9;
 entries[2].rxInfo.length=SIZE_MAX;entries[2].timeMark=7;entries[2].portIndex=8;entries[2].index=9;
 entries[3].rxInfo.length=SIZE_MAX;entries[3].timeMark=UINT32_MAX;entries[3].portIndex=UINT32_MAX;entries[3].index=UINT32_MAX;
 const uint32_t values[]={0,1,7,8,9,65535,UINT32_MAX-1,UINT32_MAX};
 const unsigned lengths[]={0,1,4};
 for(unsigned n=0;n<3;n++) {
  ctx.numNeighbors=lengths[n];
  for(unsigned a=0;a<8;a++)for(unsigned b=0;b<8;b++)for(unsigned c=0;c<8;c++)check(&ctx,values[a],values[b],values[c]);
 }
 ctx.numNeighbors=4;
 for(unsigned key=0;key<=65535;key++){check(&ctx,key,8,9);check(&ctx,7,key,9);check(&ctx,7,8,key);}
 ctx.numNeighbors=0;ctx.neighbors=entries+4;check(&ctx,UINT32_MAX,UINT32_MAX,UINT32_MAX);
 ctx.neighbors=NULL;check(&ctx,0,0,0);
 assert(calls==198146);printf("calls=%u; tuple-boundary and full uint16 coordinate controls, reverse first-match oracle and full context/table frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:
 v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':198146,'scope':'Actual remote-table lookup; 8x8x8 uint32 boundary tuples across three table sizes, three complete uint16 coordinate sweeps, empty NULL/one-past tables, reverse earliest-match oracle and full context/table frames.'});print((out/'run.log').read_text())
