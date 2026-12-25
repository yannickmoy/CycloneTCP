"""Check callers and the constant-result dependency for the all-inactive specialization."""
import argparse,pathlib,json,sys,shlex,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='coapServerFindObserver';src=run/'command.json';view=run/'view/coap/coap_server_observe.c';entry=out/'entry.c';entry.write_text('#include "'+str(view)+'"\n'+r'''#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 CoapServerContext context;CoapObserver observers[4];
 for(unsigned j=0;j<4;j++)observers[j].state=COAP_OBSERVER_STATE_UNREGISTERED;
 context.numObservers=(uint_t)Frama_C_interval(0,4);context.observers=observers;
 CoapObserver *result=coapServerFindObserver(&context,NULL,SIZE_MAX);
 /*@ assert returned_null: result==\null; */
 /*@ assert interface_unwritten: !\initialized(&context.localInterface); */
 /*@ assert token_length_unwritten: !\initialized(&observers[0].tokenLen); */
 /*@ assert state_frame: observers[0].state==COAP_OBSERVER_STATE_UNREGISTERED; */
 static const CoapObserver readonly[2]={{0},{0}};
 context.numObservers=2;context.observers=(CoapObserver *)readonly;
 result=coapServerFindObserver(&context,NULL,SIZE_MAX);
 /*@ assert readonly_null: result==\null; */
 CoapServerContext empty;empty.numObservers=0;
 result=coapServerFindObserver(&empty,NULL,SIZE_MAX);
 /*@ assert empty_null: result==\null; */
 /*@ assert empty_unwritten: !\initialized(&empty.observers); */
}

''')
a=json.load(src.open());a=a[:a.index('-then')];a=[str(entry) if x==str(view) else x for x in a];a+=['-main','proofEvaGeneratedEntry','-no-lib-entry','-then','-warn-invalid-pointer','-rte','-rte-select',fn+',ipCompAddr','-rte-initialized',fn+',ipCompAddr','-then','-no-rte','-deps','-show-indirect-deps','-from-verify-assigns','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-then','-report','-report-csv',str(out/'properties.csv'),'-save',str(out/'eva.sav')]
extra={src,view,view.with_suffix('.h'),entry,run/'inputs-before.json',pathlib.Path(__file__).resolve()};extra.update(pathlib.Path(k) for k in json.load((run/'inputs-before.json').open()) if pathlib.Path(k).suffix in ['.conf','.h']);before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
rs=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'ipCompAddr','proofEvaGeneratedEntry']];v.write_json(out/'result.json',{'checks':rs,'inputs_unchanged':True});print(dict(collections.Counter((x['function'],x['status']) for x in rs)),flush=True)
assert any(x['property kind']=='from clause' and x['status']=='Valid' for x in rs if x['function']==fn)
assert all(x['status'] in ['Valid','Dead'] for x in rs)
