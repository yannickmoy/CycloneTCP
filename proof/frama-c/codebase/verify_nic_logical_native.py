"""Exercise actual bounded VLAN parent traversal, preserving complete node frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__nic.c';native=profile/'native-command.txt';control=out/'control.c';module=r/'core/ethernet.c';decl=re.findall(r'^const MacAddr MAC_UNSPECIFIED_ADDR = .*?;\s*$',module.read_text(),re.M);assert len(decl)==1;fixture=out/'constant.c';fixture.write_text('#include "core/net.h"\n'+decl[0].strip()+'\n');v.write_json(out/'constant.json',{'source':str(module),'source_sha256':v.digest(module),'exact_declaration':decl[0].strip(),'fixture_sha256':v.digest(fixture)})
control.write_text(r'''#include "core/nic.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if ETH_VLAN_SUPPORT != ENABLED
#error Requires enabled VLAN traversal
#endif
static unsigned long calls;
static void check(unsigned graph,unsigned mask,unsigned count,unsigned root,unsigned seed){
 NetContext context;NetInterface nodes[3];memset(&context,seed,sizeof context);memset(nodes,seed,sizeof nodes);
 context.numInterfaces=count;
 for(unsigned k=0;k<3;k++){
  nodes[k].netContext=&context;unsigned parent=(graph>>(2*k))&3U;nodes[k].parent=parent==3?NULL:&nodes[parent];
  memset(&nodes[k].macAddr,0,sizeof nodes[k].macAddr);if(mask&(1U<<k))nodes[k].macAddr.b[seed%6]=(unsigned char)(seed?seed:1);
 }
 unsigned char contextBefore[sizeof context],nodesBefore[sizeof nodes];memcpy(contextBefore,&context,sizeof context);memcpy(nodesBefore,nodes,sizeof nodes);
 NetInterface *expected=&nodes[root];
 for(unsigned i=0;i<count;i++){
  unsigned nonzero=0;for(unsigned j=0;j<6;j++)nonzero|=expected->macAddr.b[j];
  if(nonzero || expected->parent==NULL)break;expected=expected->parent;
 }
 NetInterface *actual=nicGetLogicalInterface(&nodes[root]);calls++;assert(actual==expected);
 assert(memcmp(nodesBefore,nodes,sizeof nodes)==0 && memcmp(contextBefore,&context,sizeof context)==0);
}
int main(void){
 for(unsigned graph=0;graph<64;graph++)for(unsigned mask=0;mask<8;mask++)for(unsigned count=0;count<=8;count++)for(unsigned root=0;root<3;root++)for(unsigned seed=0;seed<256;seed++)check(graph,mask,count,root,seed);
 NetContext context;NetInterface root,unwritten;root.netContext=&context;context.numInterfaces=0;
 assert(nicGetLogicalInterface(&root)==&root);calls++;
 memset(&root.macAddr,0,sizeof root.macAddr);root.macAddr.b[5]=1;context.numInterfaces=UINT32_MAX;
 assert(nicGetLogicalInterface(&root)==&root);calls++;
 memset(&root.macAddr,0,sizeof root.macAddr);root.parent=&unwritten;context.numInterfaces=1;
 assert(nicGetLogicalInterface(&root)==&unwritten);calls++;
 root.parent=NULL;context.numInterfaces=UINT32_MAX;assert(nicGetLogicalInterface(&root)==&root);calls++;
 assert(calls==3538948UL);printf("actual_calls=%lu; all three-node parent graphs, zero/nonzero address masks, bounded cycles, full frames and unread-field cases passed\n",calls);
}
''')
extra={native,module,fixture,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a += [str(fixture),'-O1','-g','-fno-builtin-memcmp','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();assert 'actual_calls=3538948;' in text;v.write_json(out/'result.json',{'actual_calls':3538948,'inputs_unchanged':True,'scope':'Actual VLAN-enabled body and exact source-extracted MAC_UNSPECIFIED_ADDR constant. All 64 three-node parent graphs including cycles, eight zero/nonzero address masks, count 0..8, three roots and 256 byte seeds. Full context/node frames; zero count with unread MAC/parent, UINT_MAX first-match/null-parent, and last-step return of unwritten node. No replacement function implementation.'});print(text)
