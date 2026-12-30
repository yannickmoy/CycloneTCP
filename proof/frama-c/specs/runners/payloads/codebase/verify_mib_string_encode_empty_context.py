"""Validate unchanged bytes and dependencies for implied-empty encoders, including NULL/unwritten/read-only storage."""
import argparse,pathlib,json,sys,shlex,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();src=run/'command.json';view=run/'view/mibs/mib_common.c';entry=out/'entry.c'
text='#include "'+str(view)+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'
for sign,lo,hi in [('positive',1,2147483647),('negative',-2147483648,-1)]:
 text+=f''' {{ size_t cap=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);int mode=Frama_C_interval({lo},{hi});
 uint8_t out[1];size_t pos;error_t e=mibEncodeOctetString(out,cap,&pos,NULL,0,mode);
 /*@ assert octet_{sign}: e==NO_ERROR; */
 /*@ assert octet_frame_{sign}: !\\initialized(&out[0]) && !\\initialized(&pos); */
 static const char_t empty[]="";e=mibEncodeString(out,cap,&pos,empty,mode);
 /*@ assert string_{sign}: e==NO_ERROR; */
 /*@ assert string_frame_{sign}: !\\initialized(&out[0]) && !\\initialized(&pos); */
 e=mibEncodeOctetString(NULL,cap,NULL,NULL,0,mode);
 /*@ assert null_octet_{sign}: e==NO_ERROR; */
 e=mibEncodeString(NULL,cap,NULL,empty,mode);
 /*@ assert null_string_{sign}: e==NO_ERROR; */
 }}\n'''
text+=''' { static const uint8_t out[1]={91};static const size_t pos=SIZE_MAX;static const char_t empty[]={0};error_t e=mibEncodeOctetString((uint8_t *)out,SIZE_MAX,(size_t *)&pos,NULL,0,-1);
 /*@ assert readonly_octet: e==NO_ERROR && out[0]==91 && pos==SIZE_MAX; */
 e=mibEncodeString((uint8_t *)out,SIZE_MAX,(size_t *)&pos,empty,-1);
 /*@ assert readonly_string: e==NO_ERROR && out[0]==91 && pos==SIZE_MAX; */
 }\n}\n''';entry.write_text(text)
a=json.load(src.open());a=a[:a.index('-then')];a=[str(entry) if x==str(view) else x for x in a];fns='mibEncodeOctetString,mibEncodeString';a+=['-main','proofEvaGeneratedEntry','-no-lib-entry','-then','-warn-invalid-pointer','-rte','-rte-select',fns,'-rte-initialized',fns,'-then','-no-rte','-deps','-show-indirect-deps','-from-verify-assigns','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-then','-report','-report-csv',str(out/'properties.csv'),'-save',str(out/'eva.sav')]
extra={src,view,view.with_suffix('.h'),entry,run/'inputs-before.json',pathlib.Path(__file__)};extra.update(pathlib.Path(k) for k in json.load((run/'inputs-before.json').open()) if pathlib.Path(k).suffix in ['.conf','.h']);before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
rs=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in [*fns.split(','),'proofEvaGeneratedEntry']];v.write_json(out/'result.json',{'checks':rs,'inputs_unchanged':True});print(dict(collections.Counter((x['function'],x['status']) for x in rs)),flush=True)
assert len([x for x in rs if x['property kind']=='from clause'])==2
assert all(x['status'] in ['Valid','Dead'] for x in rs)
