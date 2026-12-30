"""Replay caller assertions with the independently checked reset body inlined.

Only the selected callee's annotations are removed in a token-equivalent view.
Original caller assertions and native statements remain. This is separate from
modular caller acceptance and from the independent contract proof.
"""
import argparse,pathlib,json,sys,shlex,re,csv,collections,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--addresses',type=int,choices=[1,3],default=1);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='dhcpClientResetConfig';d=run/'dhcp__dhcp_client_misc.c'/fn;profile=d.parent;src=d/'eva'/fn/'command.txt';original_entry=d/'eva'/fn/'entry.c';view=out/'view';(view/'dhcp').mkdir(parents=True)
modular=json.load((d/'report.json').open());assert len(modular)==77 and all(x['passed'] for x in modular)
checks=json.load((d/'eva'/fn/'result.json').open())['wrapper_call_preconditions'];assert len(checks)==18 and all(x['status']=='Valid' for x in checks);v.write_json(out/'original-caller-preconditions.json',checks)
fingerprint=json.load((run/'run-inputs.json').open())['fingerprint'];mapping={}
for rel in ['dhcp/dhcp_client_misc.c','dhcp/dhcp_client_misc.h']:
 source=(r/rel).read_text();assert v.digest(r/rel)==fingerprint['sha256'][rel];i=source.index('void '+fn+'(');start=source.rfind('/*@',0,i);stop=source.index(';',i)+1 if rel.endswith('.h') else next(x['end'] for x in inventory.definitions(source) if x['name']==fn);span=source[start:stop];clean=re.sub(r'/\*@.*?\*/',lambda m:'\n'*m.group().count('\n'),span,flags=re.S);s=source[:start]+clean+source[stop:];assert v.verify.tokens(source)==v.verify.tokens(s);p=view/rel;p.write_text(s);mapping[rel]={'source_sha256':v.digest(r/rel),'view_sha256':v.digest(p)}
entry=out/'entry.c';entry.write_text(original_entry.read_text().replace('#include "dhcp/dhcp_client_misc.c"','#include "'+str(view/'dhcp/dhcp_client_misc.c')+'"'))
a=shlex.split(src.read_text());a[a.index(str(original_entry))]=str(entry);idx=next(i for i,x in enumerate(a) if x.endswith('interfaces/callee-contracts.c'));decl=pathlib.Path(a[idx]);ds=decl.read_text();i=ds.find('void '+fn+'(')
if i>=0:
 start=ds.rfind('/*@',0,i);stop=ds.index('*/',start)+2;assert not ds[stop:i].strip();ds=ds[:start]+'\n'*ds[start:stop].count('\n')+ds[stop:]
dview=out/'declarations.c';dview.write_text(ds);assert v.verify.tokens(ds)==v.verify.tokens(decl.read_text());a[idx]=str(dview);i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -iquote '+str(view)+f' -DIPV4_ADDR_LIST_SIZE={args.addresses} -DIPV4_DNS_SERVER_LIST_SIZE=2';i=a.index('-then');a[i:i]=['-inline-calls',fn];a[a.index('-rte-select')+1]='proofEvaGeneratedEntry';a[a.index('-rte-initialized')+1]='proofEvaGeneratedEntry';a[a.index('-report-csv')+1]=str(out/'eva-properties.csv');a[a.index('-save')+1]=str(out/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps'];a+=['-then','-print','-ocode',str(out/'normalized.c')]
c=shlex.split((d/'command.txt').read_text());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]='proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(out/'report.json');c[c.index('-wp-session')+1]=str(out/'session');c[c.index('-wp-script')+1]='init';c+=['-then','-report','-report-csv',str(out/'properties.csv')]
extra={pathlib.Path(__file__).resolve(),src,original_entry,d/'report.json',d/'eva'/fn/'result.json',d/'command.txt',entry,dview,profile/'native-command.txt',profile/'config/net_config.h',run/'run-inputs.json'}|set(view.rglob('*'));extra={x for x in extra if x.is_file()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);v.write_json(out/'view-map.json',mapping);status={}
try:
 native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P',f'-DIPV4_ADDR_LIST_SIZE={args.addresses}','-DIPV4_DNS_SERVER_LIST_SIZE=2'];one=subprocess.check_output(native,cwd=r);native[-1]=str(view/'dhcp/dhcp_client_misc.c');native[1:1]=['-iquote',str(view)];two=subprocess.check_output(native,cwd=r);assert one==two;v.write_json(out/'native-preprocessing.json',{'identical':True,'addresses':args.addresses,'dns_slots':2})
 v.command_run(a+['-then']+c,out)
except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status);assert before==after
if status.get('error'):raise SystemExit(status['error'])
s=(out/'normalized.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']=='proofEvaGeneratedEntry');body=s[f['body_start']:f['end']];assert not re.search(r'\bdhcpClientResetConfig\s*\(',body);assert 'dnsServerList' in body and 'defaultGateway' in body;assert '-inline-stmt-contracts' not in a
q=json.load((out/'report.json').open());rows=list(csv.DictReader((out/'properties.csv').open(),delimiter='\t'));rows=[x for x in rows if x['function']=='proofEvaGeneratedEntry'];v.write_json(out/'result.json',{'goals':q,'properties':rows,'source_body_inlined':True,'statements_unchanged':True,'addresses':args.addresses,'scope':'Actual-body caller properties only; original independent contract and modular caller reports retained separately.'});print('actual-body caller',args.addresses,len(q),sum(x['passed'] for x in q),dict(collections.Counter(x['status'] for x in rows)))
if not q or not all(x['passed'] for x in q) or not rows or not all(x['status']=='Valid' for x in rows):raise SystemExit(1)
