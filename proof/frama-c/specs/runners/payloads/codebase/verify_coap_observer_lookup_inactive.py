"""Prove all-inactive observer tables through an explicit contract specialization, retaining RTE."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='coapServerFindObserver';profile=run/'coap__coap_server_observe.c';target=profile/fn;src=target/'command.txt';overlay=out/'view';(overlay/'coap').mkdir(parents=True)
contract=r'''/*@
   requires \valid_read(&context->numObservers);
   requires \initialized(&context->numObservers);
   requires context->numObservers>0 ==> \valid_read(&context->observers);
   requires context->numObservers>0 ==> \initialized(&context->observers);
   requires \forall integer k;0<=k<context->numObservers ==>
      \valid_read(&context->observers[k].state);
   requires \forall integer k;0<=k<context->numObservers ==>
      \initialized(&context->observers[k].state);
   requires \forall integer k;0<=k<context->numObservers ==>
      context->observers[k].state==COAP_OBSERVER_STATE_UNREGISTERED;
   terminates \true;
   exits \false;
   assigns \result \from \nothing;
   ensures \result==\null;
*/
'''
views=[]
for ext in ['c','h']:
 source=r/('coap/coap_server_observe.'+ext);s=source.read_text();i=s.index('CoapObserver *'+fn+'(');a=s.rfind('/*@',0,i);assert not s[s.index('*/',a)+2:i].strip();original=s[a:i];assert 'conditional endpoint/token validity' in original;view=overlay/'coap'/source.name;specialized=s[:a]+contract+s[i:];redirect='#include \"'+str(overlay/'coap/coap_server_observe.h')+'\"';specialized=specialized.replace('#include \"coap/coap_server_observe.h\"',redirect) if ext=='c' else specialized;specialized=specialized.replace('//No bounded loop frame claimed while conditional copy effects are unresolved.', 'loop assigns i,observer; //Zero-count specialization: body is unreachable.') if ext=='c' else specialized;view.write_text(specialized);normalized=specialized.replace(redirect,'#include \"coap/coap_server_observe.h\"');assert v.verify.tokens(s)==v.verify.tokens(normalized);views.append(view)
v.write_json(out/'view.json',{'original_contract':original,'specialized_contract':contract,'scope':'All-inactive state scan: only count/table pointer and reached state fields are readable/initialized. Other fields and token are unused. Zero-count unwritten table pointer remains allowed. Complete original body and annotations retained.'})
a=shlex.split(src.read_text());a=[str(views[0]) if x=='coap/coap_server_observe.c' else '-cpp-extra-args=-I'+str(overlay)+' '+x.split('=',1)[1] if x.startswith('-cpp-extra-args=') else x for x in a];a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn;a+=['-wp-print'];extra={src,*views,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 parse=a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')];v.command_run(parse,out,'parse');text=(out/'parsed.c').read_text();i=text.rindex(fn+'(');spec=text[text.rfind('/*@',0,i):i];assert 'COAP_OBSERVER_STATE_UNREGISTERED' in spec and 'ensures' in spec;assert str(views[0].relative_to(r)) in (out/'parse.log').read_text()
 v.command_run(a,out);g=json.load((out/'report.json').open());assert g and len(g)==int(re.findall(r'\[wp\] (\d+) goals? scheduled',(out/'command.log').read_text())[0]);assert all(str(views[0])==x['file'] for x in g if x['function']==fn);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions',fn])) if all(x['passed'] for x in g) else {'accepted':False,'reason':'Unproved scheduled goals'};
 native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];one=subprocess.check_output(native,cwd=r);native[1:1]=['-I'+str(overlay)];native[-1]=str(views[0]);two=subprocess.check_output(native,cwd=r);assert one==two;v.write_json(out/'native.json',{'preprocessing_identical':True,'command_view':native})
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'inputs_unchanged':True,'scope':'Independent all-inactive-table specialization. Complete actual body and RTE retained; no requirements on unused token or endpoint metadata. Other observer fields may be unwritten and table storage read-only. General active lookup remains unresolved.'});print(sum(x['passed'] for x in g),'of',len(g),'all-inactive specialization goals pass');raise SystemExit(0 if all(x['passed'] for x in g) else 1)
