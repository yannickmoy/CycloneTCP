"""Verify request-message access with the actual state-change helper inlined at INIT."""
import argparse,pathlib,json,sys,shlex,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--context',action='store_true');args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='coapClientGetRequestMessage';helper='coapClientChangeRequestState';file='coap/coap_client_request.c';profile=run/file.replace('/','__');d=profile/fn;src=d/'command.txt';fingerprint=json.load((run/'run-inputs.json').open())['fingerprint']
for f in [file,file[:-2]+'.h','coap/coap_client_misc.c','coap/coap_client_misc.h']:
 assert v.digest(r/f)==fingerprint['sha256'][f],f
view=out/'view';(view/'coap').mkdir(parents=True);mapping={}
for rel in ['coap/coap_client_misc.c','coap/coap_client_misc.h']:
 s=(r/rel).read_text();i=next(x['start'] for x in inventory.definitions(s) if x['name']==helper) if rel.endswith('.c') else s.index('error_t '+helper+'(');a=s.rfind('/*@',0,i);assert not s[s.index('*/',a)+2:i].strip();assert 'requires' not in s[a:i];modified=s[:a]+s[i:];assert v.verify.tokens(s)==v.verify.tokens(modified);(view/rel).write_text(modified);mapping[rel]={'removed_candidate_contract':s[a:i],'c_tokens_identical':True}
v.write_json(out/'view-map.json',mapping)
a=shlex.split(src.read_text());extra={run/'run-inputs.json',src,profile/'native-command.txt',profile/'config/net_config.h',run/'why3.conf',pathlib.Path(__file__).resolve()}|set(view.rglob('*.c'))|set(view.rglob('*.h'))
def adapt(a):
 i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]=a[i].replace('-cpp-extra-args=','-cpp-extra-args=-I'+str(view)+' ');a[1:1]=['-cpp-command','gcc -C -E','-cpp-frama-c-compliant'];a=[str(view/'coap/coap_client_misc.c') if x=='coap/coap_client_misc.c' else x for x in a]
 if str(view/'coap/coap_client_misc.c') not in a:a.insert(a.index('-then'),str(view/'coap/coap_client_misc.c'))
 a[a.index('-then'):a.index('-then')]=['-inline-calls',helper]
 assert '-inline-stmt-contracts' not in a
 return a
a=adapt(a);a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a[a.index('-rte-initialized')+1]=fn
if args.context:
 es=d/'eva'/fn/'command.txt';entry=d/'eva'/fn/'entry.c';extra|={es,entry};e=adapt(shlex.split(es.read_text()));names=[fn,'osAcquireMutex','osReleaseMutex','proofEvaGeneratedEntry'];e[e.index('-rte-select')+1]=','.join(names[:-1]);e[e.index('-rte-initialized')+1]=','.join(names[:-1]);e[e.index('-report-csv')+1]=str(out/'eva-properties.csv');e[e.index('-save')+1]=str(out/'eva.sav');i=e.index('-eva');e[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]=','.join(names);c[c.index('-wp-script')+1]='init';c+=['-then','-report','-report-csv',str(out/'properties.csv')];a=e+['-then']+c
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
parse=a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')];v.command_run(parse,out,'parse');s=(out/'parsed.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];assert helper+'(' not in body and 'requires' not in body and 'ensures' not in body;v.write_json(out/'body-view.json',{'callee_inlined':True,'callee_statement_contract_absent':True,'removed_preconditions':0,'helper_scope':'Only actual call at COAP_REQ_STATE_INIT, not general helper certification.'});v.command_run(a,out)
checks=[]
for original,modified in [('coap/coap_client_misc.c',str(view/'coap/coap_client_misc.c')),(file,file)]:
 native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]=original;one=subprocess.check_output(native,cwd=r);native[1:1]=['-I'+str(view)];native[-1]=modified;two=subprocess.check_output(native,cwd=r);assert one==two;checks.append({'file':original,'native_preprocessing_identical':True,'view_command':native})
v.write_json(out/'native.json',checks);g=json.load((out/'report.json').open());after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after});v.write_json(out/'result.json',{'goals':g});print('goals',len(g),sum(x['passed'] for x in g),flush=True);assert before==after
if args.context:
 rows=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in names];v.write_json(out/'properties.json',rows);print('properties',dict(collections.Counter(x['status'] for x in rows)),flush=True);assert rows and all(x['status']=='Valid' for x in rows)
else:v.check_goals(out,fn)
assert g and all(x['passed'] for x in g)
