"""Validate the loopback dependency clause over the complete 127/8 input range."""
import argparse,pathlib,json,csv,shlex,sys
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='ipv4IsLocalHostAddr';d=run/'ipv4__ipv4_misc.c'/fn;src=d/'eva'/fn/'command.txt';original_entry=d/'eva'/fn/'entry.c';entry=out/'entry.c'
entry.write_text(r'''#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 NetContext context;
 unsigned choice=Frama_C_interval(0,2);
 NetContext *pointer=choice==0?NULL:choice==1?&context:&context+1;
 uint32_t suffix=Frama_C_unsigned_long_long_interval(0,0xFFFFFFU);
 Ipv4Addr address=(suffix<<8)|127U;
 /*@ assert loopback_domain: ipv4IsLoopbackAddr(address); */
 bool_t result=ipv4IsLocalHostAddr(pointer,address);
 /*@ assert exact: result==TRUE; */
 /*@ assert count_unread: !\initialized(&context.numInterfaces); */
 /*@ assert table_unread: !\initialized(&context.interfaces); */
}
''')
extra={src,original_entry,entry,pathlib.Path(__file__).resolve(),run/'why3.conf',d.parent/'config/net_config.h'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(src.read_text());a[a.index(str(original_entry.relative_to(r))) if str(original_entry.relative_to(r)) in a else a.index(str(original_entry))]=str(entry);a[a.index('-report-csv')+1]=str(out/'properties.csv');a[a.index('-save')+1]=str(out/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;rows=list(csv.DictReader((out/'properties.csv').open(),delimiter='\t'));deps=[x for x in rows if x['function']==fn and x['property kind']=='from clause'];controls=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion'];loopback=[x for x in deps if 'context' not in x['property']];v.write_json(out/'result.json',{'dependencies':deps,'loopback':loopback,'controls':controls,'scope':'Full 24-bit suffix of 127/8 under the reviewed little-endian profile, NULL/live/one-past context pointers and uninitialized metadata. Table/empty behavior properties are outside this caller; their dependency clauses are checked in the general caller.'});print('loopback',[(x['status'],x['property']) for x in loopback],'controls',[(x['status'],x['property']) for x in controls],flush=True);assert len(loopback)==1 and loopback[0]['status']=='Valid';assert len(controls)==4 and all(x['status']=='Valid' for x in controls)
