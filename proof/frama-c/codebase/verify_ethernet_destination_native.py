"""Exercise actual destination filtering and bounded logical-interface traversal."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ethernet_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>
#include <string.h>
_Static_assert(ETH_VLAN_SUPPORT==ENABLED && IGMP_ROUTER_SUPPORT==DISABLED && MAC_ADDR_FILTER_SIZE==12 && sizeof(MacAddr)==6,"Reviewed enabled VLAN/filter profile");
static NetInterface nodes[3],saved[3];static NetContext context,savedContext;static unsigned long regular,graphs,readonly_calls,aliases,partial;
static int equal(const MacAddr *a,const MacAddr *b){for(unsigned j=0;j<6;j++)if(a->b[j]!=b->b[j])return 0;return 1;}
static int zero(const MacAddr *a){for(unsigned j=0;j<6;j++)if(a->b[j])return 0;return 1;}
static int broadcast(const MacAddr *a){for(unsigned j=0;j<6;j++)if(a->b[j]!=255)return 0;return 1;}
static error_t oracle(NetInterface *root,const MacAddr *address){NetInterface *node=root;uint_t bound=root->netContext->numInterfaces;for(uint_t i=0;i<bound;i++){if(!zero(&node->macAddr)||!node->parent)break;node=node->parent;}if(equal(address,&node->macAddr)||broadcast(address))return NO_ERROR;if(address->b[0]%2)for(unsigned j=0;j<12;j++)if(root->macAddrFilter[j].refCount && equal(address,&root->macAddrFilter[j].addr))return NO_ERROR;return ERROR_INVALID_ADDRESS;}
static void run(NetInterface *root,const MacAddr *query){error_t expected=oracle(root,query);memcpy(saved,nodes,sizeof nodes);memcpy(&savedContext,&context,sizeof context);MacAddr old;memcpy(&old,query,sizeof old);assert(ethCheckDestAddr(root,query)==expected);assert(!memcmp(saved,nodes,sizeof nodes));assert(!memcmp(&savedContext,&context,sizeof context));assert(!memcmp(&old,query,sizeof old));}
static void fill(unsigned sample){memset(nodes,0,sizeof nodes);memset(&context,0,sizeof context);for(unsigned n=0;n<3;n++){nodes[n].netContext=&context;nodes[n].macAddr.b[0]=2+2*n;nodes[n].macAddr.b[4]=sample/256;nodes[n].macAddr.b[5]=sample%256;for(unsigned j=0;j<12;j++){nodes[n].macAddrFilter[j].refCount=(sample+j)%3==0?0:sample+1;nodes[n].macAddrFilter[j].addr.b[0]=1;nodes[n].macAddrFilter[j].addr.b[4]=j;nodes[n].macAddrFilter[j].addr.b[5]=sample%256;}}}
static const NetContext readonly_context={.numInterfaces=0};
static const NetInterface readonly_interface={.netContext=(NetContext*)&readonly_context,.macAddr={.b={2,0,0,0,0,0}}};
static const MacAddr readonly_queries[]={ {.b={2,0,0,0,0,0}}, {.b={255,255,255,255,255,255}}, {.b={4,0,0,0,0,0}} };
int main(void){
 for(unsigned sample=0;sample<65536;sample++){
  fill(sample);context.numInterfaces=sample%2?UINT32_MAX:0;MacAddr query;
  for(unsigned k=0;k<8;k++){
   if(k==0)query=nodes[0].macAddr;else if(k==1)memset(&query,255,sizeof query);else if(k==2){query=nodes[0].macAddr;query.b[0]=4;}else if(k==3){memset(&query,0,sizeof query);query.b[0]=1;}else if(k==4)query=nodes[0].macAddrFilter[0].addr;else if(k==5)query=nodes[0].macAddrFilter[11].addr;else if(k==6)query=nodes[0].macAddrFilter[sample%12].addr;else{memset(&query,0,sizeof query);query.b[0]=sample%256;query.b[4]=sample/256;query.b[5]=sample%256;}
   run(&nodes[0],&query);regular++;
  }
  run(&nodes[0],&nodes[0].macAddr);aliases++;
  run(&nodes[0],&nodes[0].macAddrFilter[sample%12].addr);aliases++;
  unsigned pick=sample%3;assert(ethCheckDestAddr((NetInterface*)&readonly_interface,&readonly_queries[pick])==(pick==2?ERROR_INVALID_ADDRESS:NO_ERROR));readonly_calls++;
 }
 for(unsigned graph=0;graph<64;graph++)for(unsigned mask=0;mask<8;mask++)for(unsigned bound=0;bound<6;bound++)for(unsigned root=0;root<3;root++)for(unsigned seed=0;seed<4;seed++){
  fill(seed);context.numInterfaces=bound;unsigned links=graph;for(unsigned j=0;j<3;j++){unsigned p=links%4;links/=4;nodes[j].parent=p==3?NULL:&nodes[p];if(!(mask&(1U<<j)))memset(&nodes[j].macAddr,0,sizeof(MacAddr));}
  MacAddr query=seed==0?nodes[0].macAddr:seed==1?nodes[1].macAddr:seed==2?nodes[2].macAddr:nodes[root].macAddrFilter[11].addr;run(&nodes[root],&query);graphs++;
 }
 NetInterface fresh;NetContext minimal;minimal.numInterfaces=0;fresh.netContext=&minimal;memset(&fresh.macAddr,2,sizeof fresh.macAddr);MacAddr query;memset(&query,255,sizeof query);assert(ethCheckDestAddr(&fresh,&query)==NO_ERROR);partial++;
 query=fresh.macAddr;assert(ethCheckDestAddr(&fresh,&query)==NO_ERROR);partial++;
 query.b[0]=4;assert(ethCheckDestAddr(&fresh,&query)==ERROR_INVALID_ADDRESS);partial++;
 query.b[0]=1;for(unsigned j=0;j<12;j++)fresh.macAddrFilter[j].refCount=0;assert(ethCheckDestAddr(&fresh,&query)==ERROR_INVALID_ADDRESS);partial++;
 fresh.macAddrFilter[11].refCount=UINT32_MAX;fresh.macAddrFilter[11].addr=query;assert(ethCheckDestAddr(&fresh,&query)==NO_ERROR);partial++;
 // Only the first filter entry is read on a first-entry match; later counts are outside the conservative candidate requirements.
 NetInterface early;early.netContext=&minimal;memset(&early.macAddr,2,sizeof early.macAddr);early.macAddrFilter[0].refCount=1;early.macAddrFilter[0].addr=query;assert(ethCheckDestAddr(&early,&query)==NO_ERROR);partial++;
 NetInterface root,leaf;root.netContext=&minimal;minimal.numInterfaces=1;memset(&root.macAddr,0,sizeof root.macAddr);root.parent=&leaf;memset(&leaf.macAddr,2,sizeof leaf.macAddr);query=leaf.macAddr;assert(ethCheckDestAddr(&root,&query)==NO_ERROR);partial++;
 minimal.numInterfaces=UINT32_MAX;root.parent=NULL;memset(&query,255,sizeof query);assert(ethCheckDestAddr(&root,&query)==NO_ERROR);partial++;
 printf("regular=%lu; graphs=%lu; readonly=%lu; aliases=%lu; partial=%lu; actual enabled VLAN destination filter and lookup, independent byte oracle, bounded cycles, parent graphs, sparse filters, readonly and partial inputs, whole initialized frames passed\n",regular,graphs,readonly_calls,aliases,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ethernet_misc.c','core/nic.c','core/ethernet.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|graphs|readonly|aliases|partial)=(\d+);',s)};assert len(counts)==5;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
