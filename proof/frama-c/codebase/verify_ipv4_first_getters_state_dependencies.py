"""Keep every uint32 host-state class while validating dependencies at separate calls."""
import argparse,pathlib,json,csv,shlex,sys,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='ipv4GetHostAddr';d=run/'ipv4__ipv4.c'/fn;src=d/'eva'/fn/'command.txt';a=shlex.split(src.read_text());old=next(x for x in a if x.endswith('/entry.c'));view=out/'entry.c'
s='#include "ipv4/ipv4.c"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(IPV4_ADDR_STATE_VALID==2 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed state partition");\nvoid proofEvaGeneratedEntry(void) {\n NetInterface interface[3];NetContext net;Ipv4Addr output;\n ipv4GetHostAddr(NULL,&output+1);ipv4GetHostAddr(interface+3,NULL);\n ipv4GetHostAddrEx(NULL,UINT32_MAX,&output+1);ipv4GetHostAddrEx(interface+3,0,NULL);ipv4GetHostAddrEx(interface+3,UINT32_MAX,&output);\n Ipv4Addr value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);\n'
for k,state in enumerate(['Frama_C_interval(0,1)','IPV4_ADDR_STATE_VALID','Frama_C_unsigned_long_long_interval(3,UINT32_MAX)']):
 s+=f' interface[{k}].netContext=&net;interface[{k}].ipv4Context.addrList[0].state=(Ipv4AddrState){state};\n'
 if k==1:s+=f' interface[{k}].ipv4Context.addrList[0].addr=value;\n'
 for dest in ['&output',f'&interface[{k}].ipv4Context.addrList[0].addr',f'&interface[{k}].id']:s+=f' ipv4GetHostAddr(&interface[{k}],{dest});\n'
view.write_text(s+'}\n');a[a.index(old)]=str(view);a[a.index('-report-csv')+1]=str(out/'properties.csv');a[a.index('-save')+1]=str(out/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];extra={src,view,d.parent/'config/net_config.h',run/'why3.conf'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
rows=list(csv.DictReader((out/'properties.csv').open(),delimiter='\t'));deps=[x for x in rows if x['function'] in [fn,fn+'Ex'] and x['property kind']=='from clause'];pre=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind'] in ['precondition of '+fn,'precondition of '+fn+'Ex']];v.write_json(out/'result.json',{'dependencies':deps,'caller_requirements':pre});print('Dependencies',collections.Counter((x['function'],x['status']) for x in deps),'caller requirements',collections.Counter(x['status'] for x in pre));assert deps and all(x['status']=='Valid' for x in deps);assert pre and all(x['status']=='Valid' for x in pre)
