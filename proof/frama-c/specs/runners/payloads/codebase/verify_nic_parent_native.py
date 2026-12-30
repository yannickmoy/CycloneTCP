"""Compare three-node parent traversal against transitive closure for every graph."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__nic.c';src=profile/'native-command.txt';h=out/'control.c';h.write_text(r'''
#include "core/nic.c"
#include <assert.h>
#include <stdint.h>
#include <string.h>
#include <stdio.h>
int main(void) {
 unsigned calls=0;
 for(unsigned graph=0;graph<64;graph++) {
  NetContext net={0};NetInterface pool[3]={0},outsider;net.numInterfaces=3;net.interfaces=pool;
  unsigned code=graph;unsigned reach[3][3]={{1,0,0},{0,1,0},{0,0,1}};
  for(unsigned k=0;k<3;k++){unsigned parent=code%4;code/=4;pool[k].netContext=&net;pool[k].parent=parent==3 ? NULL : &pool[parent];if(parent<3)reach[k][parent]=1;}
  for(unsigned middle=0;middle<3;middle++)for(unsigned from=0;from<3;from++)for(unsigned to=0;to<3;to++)reach[from][to]|=reach[from][middle] && reach[middle][to];
  unsigned char before[sizeof(pool)];memcpy(before,pool,sizeof(pool));
  for(unsigned root=0;root<3;root++)for(unsigned target=0;target<6;target++) {
   NetInterface *query=target<3 ? &pool[target] : target==3 ? NULL : target==4 ? pool+3 : &outsider;
   bool_t expected=target<3 && reach[root][target] ? TRUE : FALSE;
   bool_t actual=nicIsParentInterface(&pool[root],query);assert(actual==expected);assert(memcmp(before,pool,sizeof(pool))==0);calls++;
  }
 }
 NetContext empty;NetInterface single,others[3],outsider;empty.numInterfaces=0;single.netContext=&empty;
 NetInterface *queries[]={&single,NULL,&others[0],&others[1],&others[2],others+3,&outsider};
 for(unsigned i=0;i<7;i++){assert(nicIsParentInterface(&single,queries[i])==FALSE);calls++;}
 assert(calls==1159);printf("calls=%u; all 64 three-node parent graphs, all roots, NULL/live/one-past targets and zero count passed\n",calls);
}
''');a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(h);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];extra={src,h,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'cases':1159,'graphs':64,'scope':'Every closed three-node parent graph with NULL/in-pool parents, all roots, six target classes, plus seven zero-count targets. Independent transitive-closure oracle; no replacement traversal implementation. Other counts/storage layouts not exhausted.'});assert before==after;print((out/'run.log').read_text())
