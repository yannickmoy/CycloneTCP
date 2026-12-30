"""Check implied-empty object-ID callers, including cursor initialized by aliased output length."""
import argparse,pathlib,json,sys,shlex,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();src=run/'command.json';view=run/'view/mibs/mib_common.c';entry=out/'entry.c'
text='#include "'+str(view)+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'
for sign,lo,hi in [('positive',1,2147483647),('negative',-2147483648,-1)]:
 text+=f''' {{ size_t cap=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);int mode=Frama_C_interval({lo},{hi});
 uint8_t out[1];size_t pos;error_t e=mibEncodeObjectIdentifier(out,cap,&pos,NULL,0,mode);
 /*@ assert encode_{sign}: e==NO_ERROR; */
 /*@ assert encode_frame_{sign}: !\\initialized(&out[0]) && !\\initialized(&pos); */
 e=mibEncodeObjectIdentifier(NULL,cap,NULL,NULL,0,mode);
 /*@ assert null_encode_{sign}: e==NO_ERROR; */
 static const size_t readonly=SIZE_MAX;size_t len;
 e=mibDecodeObjectIdentifier(NULL,0,(size_t *)&readonly,out,cap,&len,mode);
 /*@ assert decode_{sign}: e==NO_ERROR && len==0 && readonly==SIZE_MAX; */
 /*@ assert decode_frame_{sign}: !\\initialized(&out[0]); */
 size_t alias;e=mibDecodeObjectIdentifier(NULL,0,&alias,NULL,cap,&alias,mode);
 /*@ assert alias_{sign}: e==NO_ERROR && alias==0; */
 /*@ assert initialized_alias_{sign}: \\initialized(&alias); */
 }}\n'''
text+='}\n';entry.write_text(text)
a=json.load(src.open());a=a[:a.index('-then')];a=[str(entry) if x==str(view) else x for x in a];fns='mibEncodeObjectIdentifier,mibDecodeObjectIdentifier';a+=['-main','proofEvaGeneratedEntry','-no-lib-entry','-then','-warn-invalid-pointer','-rte','-rte-select',fns,'-rte-initialized',fns,'-then','-no-rte','-deps','-show-indirect-deps','-from-verify-assigns','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-then','-report','-report-csv',str(out/'properties.csv'),'-save',str(out/'eva.sav')]
extra={src,view,view.with_suffix('.h'),entry,run/'inputs-before.json',pathlib.Path(__file__)};extra.update(pathlib.Path(k) for k in json.load((run/'inputs-before.json').open()) if pathlib.Path(k).suffix in ['.conf','.h']);before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
rs=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in [*fns.split(','),'proofEvaGeneratedEntry']];v.write_json(out/'result.json',{'checks':rs,'inputs_unchanged':True});print(dict(collections.Counter((x['function'],x['status']) for x in rs)),flush=True)
assert len([x for x in rs if x['property kind']=='from clause'])==1
assert all(x['status'] in ['Valid','Dead'] for x in rs)
