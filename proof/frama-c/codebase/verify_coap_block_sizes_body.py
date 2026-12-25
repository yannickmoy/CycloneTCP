"""Check both block setters using the actual maximum-size helper, without assumed statement contracts."""
import argparse,pathlib,json,sys,shlex,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--size',type=int);p.add_argument('--context',choices=['coapClientSetTxBlockSize','coapClientSetRxBlockSize']);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();file='coap/coap_client_block.c';profile=run/file.replace('/','__');fn=args.context or 'coapClientSetTxBlockSize';d=profile/fn;src=d/'command.txt';helper='coapClientGetMaxBlockSize';view=out/'view';(view/'coap').mkdir(parents=True);mapping={}
fp=json.load((run/'run-inputs.json').open())['fingerprint'];assert all(v.digest(r/x)==fp['sha256'][x] for x in [file,file[:-2]+'.h'])
for rel in [file,file[:-2]+'.h']:
 s=(r/rel).read_text();i=next(x['start'] for x in inventory.definitions(s) if x['name']==helper) if rel.endswith('.c') else s.index('CoapBlockSize '+helper+'(');a=s.rfind('/*@',0,i);assert not s[s.index('*/',a)+2:i].strip();assert 'requires' not in s[a:i];modified=s[:a]+s[i:];assert v.verify.tokens(s)==v.verify.tokens(modified);(view/rel).write_text(modified);mapping[rel]={'removed_contract':s[a:i],'c_tokens_identical':True}
v.write_json(out/'view-map.json',mapping);extra={run/'run-inputs.json',src,run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',pathlib.Path(__file__).resolve()}|set(view.rglob('*.c'))|set(view.rglob('*.h'))
def adapt(a):
 i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]=a[i].replace('-cpp-extra-args=','-cpp-extra-args=-I'+str(view)+' ')
 if args.size is not None:a[i]+=' -DCOAP_MAX_MSG_SIZE='+str(args.size)
 a=[str(view/file) if x==file else x for x in a];a[1:1]=['-cpp-command','gcc -C -E','-cpp-frama-c-compliant'];i=a.index('-then');a[i:i]=['-inline-calls',helper];assert '-inline-stmt-contracts' not in a;return a
a=adapt(shlex.split(src.read_text()));names=['coapClientSetTxBlockSize','coapClientSetRxBlockSize']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(names)
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session')
if args.context:
 es=d/'eva'/fn/'command.txt';entry=d/'eva'/fn/'entry.c';extra|={es,entry};e=adapt(shlex.split(es.read_text()));names=[fn,'osAcquireMutex','osReleaseMutex','proofEvaGeneratedEntry'];e[e.index('-rte-select')+1]=','.join(names[:-1]);e[e.index('-rte-initialized')+1]=','.join(names[:-1]);e[e.index('-report-csv')+1]=str(out/'eva-properties.csv');e[e.index('-save')+1]=str(out/'eva.sav');i=e.index('-eva');e[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]=','.join(names);c[c.index('-wp-script')+1]='init';c+=['-then','-report','-report-csv',str(out/'properties.csv')];a=e+['-then']+c
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.command_run(a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')],out,'parse');s=(out/'parsed.c').read_text();checks=[]
for f in inventory.definitions(s):
 if f['name'] in ['coapClientSetTxBlockSize','coapClientSetRxBlockSize']:
  body=s[f['body_start']:f['end']];assert helper+'(' not in body and 'requires' not in body and 'ensures' not in body;checks.append(f['name'])
assert len(checks)==2;v.write_json(out/'body-view.json',{'helper_inlined_without_statement_contract':checks,'size':args.size});v.command_run(a,out)
n=shlex.split((profile/'native-command.txt').read_text());n.remove('-fsyntax-only');n[1:1]=['-E','-P']
if args.size is not None:n.insert(1,'-DCOAP_MAX_MSG_SIZE='+str(args.size))
one=subprocess.check_output(n,cwd=r);n[1:1]=['-I'+str(view)];n[-1]=str(view/file);two=subprocess.check_output(n,cwd=r);assert one==two;v.write_json(out/'native.json',{'native_preprocessing_identical':True,'command':n});g=json.load((out/'report.json').open());after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after});v.write_json(out/'result.json',{'goals':g,'size':args.size});print('body',args.size,args.context,len(g),sum(x['passed'] for x in g),flush=True);assert before==after
if args.context:
 rows=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in names];v.write_json(out/'properties.json',rows);print('properties',dict(collections.Counter(x['status'] for x in rows)),flush=True)
assert g and all(x['passed'] for x in g)
