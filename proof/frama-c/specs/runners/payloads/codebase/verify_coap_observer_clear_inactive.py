"""Prove inactive calls through an explicit contract specialization, retaining RTE."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='coapServerDeleteObserver';profile=run/'coap__coap_server_observe.c';target=profile/fn;src=target/'command.txt';overlay=out/'view';(overlay/'coap').mkdir(parents=True)
contract=r'''/*@
   requires \valid_read(&observer->state);
   requires \initialized(&observer->state);
   requires observer->state==COAP_OBSERVER_STATE_UNREGISTERED;
   terminates \true;
   exits \false;
   assigns \nothing;
   ensures observer->state==COAP_OBSERVER_STATE_UNREGISTERED;
   ensures \initialized(&observer->state);
*/
'''
views=[]
for ext in ['c','h']:
 source=r/('coap/coap_server_observe.'+ext);s=source.read_text();i=s.index('void '+fn+'(');a=s.rfind('/*@',0,i);assert not s[s.index('*/',a)+2:i].strip();original=s[a:i];assert 'behavior inactive:' in original and 'assumes observer->state==COAP_OBSERVER_STATE_UNREGISTERED;' in original;view=overlay/'coap'/source.name;specialized=s[:a]+contract+s[i:];redirect='#include \"'+str(overlay/'coap/coap_server_observe.h')+'\"';specialized=specialized.replace('#include \"coap/coap_server_observe.h\"',redirect) if ext=='c' else specialized;view.write_text(specialized);normalized=specialized.replace(redirect,'#include \"coap/coap_server_observe.h\"');assert v.verify.tokens(s)==v.verify.tokens(normalized);views.append(view)
v.write_json(out/'view.json',{'original_contract':original,'specialized_contract':contract,'scope':'Specializes the maintained inactive behavior by taking its state==UNREGISTERED assumption as an explicit precondition. Preserves common readable/initialized state requirements and postconditions. Active writable-byte condition is vacuous. Complete original C function body and both C/H declarations retained; no runtime source change.'})
a=shlex.split(src.read_text());a=[str(views[0]) if x=='coap/coap_server_observe.c' else '-cpp-extra-args=-I'+str(overlay)+' '+x.split('=',1)[1] if x.startswith('-cpp-extra-args=') else x for x in a];a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a+=['-wp-print'];extra={src,*views,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 parse=a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')];v.command_run(parse,out,'parse');text=(out/'parsed.c').read_text();i=text.rindex('void '+fn+'(');spec=text[text.rfind('/*@',0,i):i];assert 'requires observer->state ≡ COAP_OBSERVER_STATE_UNREGISTERED;' in spec and 'behavior active:' not in spec;assert str(views[0].relative_to(r)) in (out/'parse.log').read_text()
 v.command_run(a,out);g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g);assert all(str(views[0])==x['file'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions',fn]));
 native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];one=subprocess.check_output(native,cwd=r);native[1:1]=['-I'+str(overlay)];native[-1]=str(views[0]);two=subprocess.check_output(native,cwd=r);assert one==two;v.write_json(out/'native.json',{'preprocessing_identical':True,'command_view':native})
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'inputs_unchanged':True,'scope':'Independent proof only for initialized readable state equal to UNREGISTERED in the unchanged default below-INFO profile. All RTE retained; no requirement that inactive storage be writable or other fields initialized. Complete original function body, explicit C/H contract specialization and native preprocessing equality. Active clearing/full function remain unresolved.'});print(len(g),'inactive specialization goals pass with RTE')
