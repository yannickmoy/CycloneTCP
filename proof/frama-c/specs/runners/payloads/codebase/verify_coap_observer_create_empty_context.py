"""Check callers and the constant-result dependency for the zero-count specialization."""
import argparse,pathlib,json,sys,shlex,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='coapServerCreateObserver';src=run/'command.json';view=run/'view/coap/coap_server_observe.c';entry=out/'entry.c';entry.write_text('#include "'+str(view)+'"\n'+r'''#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 CoapServerContext empty;empty.numObservers=0;
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 CoapObserver *result=coapServerCreateObserver(&empty,NULL,SIZE_MAX,NULL);
 /*@ assert returned_null: result==\null; */
 /*@ assert pointer_still_unwritten: !\initialized(&empty.observers); */
 /*@ assert count_preserved: empty.numObservers==0; */
 static const CoapServerContext readonly={0};
 result=coapServerCreateObserver((CoapServerContext *)&readonly,NULL,SIZE_MAX,NULL);
 /*@ assert readonly_null: result==\null; */
}
''')
a=json.load(src.open());a=a[:a.index('-then')];a=[str(entry) if x==str(view) else x for x in a];a+=['-main','proofEvaGeneratedEntry','-no-lib-entry','-then','-warn-invalid-pointer','-rte','-rte-select',fn+',osGetSystemTime','-rte-initialized',fn+',osGetSystemTime','-then','-no-rte','-deps','-show-indirect-deps','-from-verify-assigns','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-then','-report','-report-csv',str(out/'properties.csv'),'-save',str(out/'eva.sav')]
extra={src,view,view.with_suffix('.h'),entry,run/'inputs-before.json',pathlib.Path(__file__).resolve()};extra.update(pathlib.Path(k) for k in json.load((run/'inputs-before.json').open()) if pathlib.Path(k).suffix in ['.conf','.h']);before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
rs=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'osGetSystemTime','proofEvaGeneratedEntry']];v.write_json(out/'result.json',{'checks':rs,'inputs_unchanged':True});print(dict(collections.Counter((x['function'],x['status']) for x in rs)),flush=True)
assert any(x['property kind']=='from clause' and x['status']=='Valid' for x in rs if x['function']==fn)
assert all(x['status'] in ['Valid','Dead'] for x in rs)
