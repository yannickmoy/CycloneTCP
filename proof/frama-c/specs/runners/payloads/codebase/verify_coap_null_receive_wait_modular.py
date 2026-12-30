"""NULL-socket CoAP event and receive scopes through original helper bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['Task','ProcessEvents','WaitForDatagram','ReceiveDatagram'],required=True);p.add_argument('--helper-root',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'coap').mkdir(parents=True);(view/'core').mkdir();kind=args.function;fn='coapClient'+kind
sources={'coapClientTask':'coap/coap_client.c','coapClientProcessEvents':'coap/coap_client_misc.c','coapClientWaitForDatagram':'coap/coap_client_transport.c','coapClientReceiveDatagram':'coap/coap_client_transport.c'};source=sources[fn];profile=run/source.replace('/','__');template='coapClientWaitForDatagram' if kind in ['WaitForDatagram','ReceiveDatagram'] else fn;target=profile/template;task=kind=='Task';receive=kind=='ReceiveDatagram';wait=kind=='WaitForDatagram';active=r'context!=\null' if task else r'\true'
req=[r'\valid_read(context)',r'\initialized(&context->transportProtocol) && context->transportProtocol!=COAP_TRANSPORT_PROTOCOL_DTLS',r'\initialized(&context->socket) && context->socket==\null']
if receive:req +=[r'\valid(received)',r'\separated(received,&context->socket,&context->transportProtocol)']
else:req +=[r'\valid(&context->event) && \initialized(&context->event)']
if not receive and not wait:req +=[r'\valid(&context->response.length)',r'\initialized(&systemTicks)']
spec='/*@\n'+''.join(' requires ('+active+') ==> '+x+';\n' for x in req)+r' terminates \true; exits \false;'+'\n'
deps=r'indirect:context,indirect:context->transportProtocol,indirect:context->socket'
if task:spec+=r''' behavior invalid:
 assumes context==\null;
 assigns \result \from indirect:context;
 ensures \result==ERROR_INVALID_PARAMETER;
 behavior active:
 assumes context!=\null;
'''
if receive:
 spec+=r' assigns \result \from '+deps+',indirect:received;\n'+r' assigns *received \from indirect:received,indirect:context,indirect:context->transportProtocol;'+'\n'+r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'+r' ensures *received==0 && \initialized(received);'+'\n'
else:
 spec+=r' assigns \result,context->event'+('' if wait else ',context->response.length')+r' \from '+deps+',indirect:context->event,indirect:timeout'+('' if wait else ',indirect:systemTicks')+';\n'+r' ensures context->event==0 && \initialized(&context->event);'+'\n'
 if wait:spec+=r' ensures \result==(\old(context->event)==0 ? ERROR_TIMEOUT : ERROR_WAIT_CANCELED);'+'\n'
 else:spec+=r' ensures \result==ERROR_INVALID_PARAMETER;'+'\n'+r' ensures context->response.length==0 && \initialized(&context->response.length);'+'\n'
if task:spec+=' complete behaviors; disjoint behaviors;\n'
spec+='*/\n'
assert kind in ['Task','ProcessEvents']
helper_root=args.helper_root.resolve();helper_contracts={};reuse_records=[];reuse_inputs=set()
for helper,folder in [('coapClientWaitForDatagram','wait-first' if task else 'wait-plain')]:
 hp=helper_root/folder;hs=hp/'view/coap/coap_client_transport.c';hh=hp/'view/coap/coap_client_transport.h';cc=[]
 for pp in [hs,hh]:
  st=pp.read_text();i=st.index('error_t '+helper+'(');aa=st.rfind('/*@',0,i);z=st.index('*/',aa)+2;assert not st[z:i].strip();cc.append(st[aa:z]+'\n')
 assert cc[0]==cc[1];helper_contracts[helper]=cc[0]
 g=json.loads((hp/'independent/report.json').read_text());assert g and all(x['passed'] for x in g);assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(hp/'independent/command.log').read_text())==[str(len(g))]
 manifest=json.loads((hp/'inputs-before.json').read_text());assert manifest==json.loads((hp/'inputs-after.json').read_text())
 for path,digest in manifest.items():assert v.digest(pathlib.Path(path))==digest,path
 ha=json.loads((hp/'independent/command.json').read_text());assert ha[ha.index('-machdep')+1]=='x86_64' and ha[ha.index('-wp-model')+1]=='Typed';assert (run/'why3.conf').read_bytes()==pathlib.Path(ha[ha.index('-wp-why3-config')+1]).read_bytes()
 configs=[pathlib.Path(x) for x in manifest if x.endswith('/config/net_config.h') and str(run) in x];assert configs and any(x.read_bytes()==(profile/'config/net_config.h').read_bytes() for x in configs)
 reuse_inputs|={pathlib.Path(x) for x in manifest}|{hp/'independent/report.json',hp/'independent/command.json',hp/'inputs-before.json',hp/'inputs-after.json'}
 reuse_records.append({'function':helper,'proof_directory':str(hp),'independent_goals':len(g),'report_sha256':v.digest(hp/'independent/report.json'),'exact_contract_c_h':cc[0],'all_original_inputs_still_match':True,'same_profile_machine_model_why3':True})

nethelpers=['socketReceive','socketReceiveFrom']+([] if receive else ['socketPoll']);coaphelpers=[] if receive else ['coapClientReceiveDatagram'] if wait else ['coapClientWaitForDatagram','coapClientReceiveDatagram']
if task:coaphelpers+=['coapClientProcessEvents']
# Wait does not receive: keep only helpers on its actual path.
if wait:coaphelpers=[];nethelpers=['socketPoll']
oshelpers=['osCreateEvent','osWaitForEvent','osResetEvent','osDeleteEvent','osAcquireMutex','osReleaseMutex','osGetSystemTime'];helpers=[x for x in coaphelpers+nethelpers+oshelpers if x not in helper_contracts]
mapping=dict(sources);mapping.update({name:'core/socket.c' for name in nethelpers})
def change(s,name,contract):
 i=s.index('error_t '+name+'(');aa=s.rfind('/*@',0,i);z=s.index('*/',aa)+2;aa=i if aa<0 or s[z:i].strip() else aa;return s[:aa]+contract+s[i:]
rels=set([source,source[:-1]+'h','core/net.h','core/socket.h','core/socket.c'])|set(sources.values())|{x[:-1]+'h' for x in sources.values()}
for rel in sorted(rels):
 old=(r/rel).read_text();s=old
 for name in [fn]+coaphelpers+nethelpers:
  src=mapping[name]
  if rel in [src,src[:-1]+'h']:s=change(s,name,spec if name==fn else helper_contracts.get(name,'/* Original helper body analyzed. */\n'))
 if rel=='core/socket.c' and 'socketPoll' in nethelpers:
  f=next(x for x in inventory.definitions(s) if x['name']=='socketPoll');body=s[f['body_start']:f['end']];marker='for(i = 0; i < size; i++)';parts=body.split(marker);assert len(parts)==4;body=parts[0]
  for n,part in enumerate(parts[1:]):
   inv=r'/*@ loop invariant 0<=i<=size; loop invariant \forall integer k; 0<=k<size ==> \initialized(&eventDesc[k].socket) && eventDesc[k].socket==\null; '
   inv+= 'loop invariant status==0; loop assigns i,status;' if n==1 else 'loop assigns i;'
   inv+=' loop variant size-i; */\n';body+=inv+marker+part
  for n,mark in enumerate(['//Clear event flags','//Retrieve event flags for the current socket','//Unsubscribe previously registered events']):body=body.replace(mark,'/*@ assert excluded_socket_'+str(n)+r': \false; */'+'\n'+mark)
  s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if rel=='core/net.h':s=s.replace('#include "dhcp/dhcp_client.h"','#include "'+str(view/'core/socket.h')+'"\n#include "dhcp/dhcp_client.h"')
 for h in ['core/socket.h','coap/coap_client.h','coap/coap_client_misc.h','coap/coap_client_transport.h']:s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 (view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('extern volatile unsigned int systemTicks;\n#include "'+str(view/'core/net.h')+'"\n#include "'+str(view/'coap/coap_client.h')+'"\n#include "'+str(view/'coap/coap_client_misc.h')+'"\n#include "'+str(view/'coap/coap_client_transport.h')+'"\n#if NET_RTOS_SUPPORT != DISABLED\n#error Recorded no-RTOS profile required\n#endif\n')
s=(view/'core/socket.c').read_text();prefix=s[:s.index('//Default socket message')];parts=[]
for name in nethelpers:
 f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
sp=view/'sockets.c';sp.write_text(prefix+'\n'.join(parts)+'\n');parts=[]
for name in coaphelpers:
 if sources[name]!=source:
  s=(view/sources[name]).read_text();f=next(x for x in inventory.definitions(s) if x['name']==name);parts.append(s[f['start']:f['end']])
cp=view/'coap_helpers.c';cp.write_text('#include "'+str(profileh)+'"\n#include "coap/coap_debug.h"\n#include "debug.h"\n'+'\n'.join(parts)+'\n')
unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(sp)+'"\n#undef TRACE_LEVEL\n#define TRACE_LEVEL COAP_TRACE_LEVEL\n#include "'+str(cp)+'"\n#undef TRACE_LEVEL\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(r.parent/'Common/os_port_none.c')+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];an[-1]=source;old=subprocess.check_output(an,text=True);an[-1]=str(view/source);new=subprocess.check_output(an,text=True);assert v.verify.tokens(old)==v.verify.tokens(new);an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in coaphelpers+nethelpers+oshelpers+[fn]:
 an[-1]=str(r.parent/'Common/os_port_none.c') if name in oshelpers else mapping[name];separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]),name;audit.append(name)
for rec in reuse_records:
 name=rec['function'];other=(pathlib.Path(rec['proof_directory'])/'view/coap/coap_client_transport.c').read_text();current=(view/'coap/coap_client_transport.c').read_text();f1=next(x for x in inventory.definitions(other) if x['name']==name);f2=next(x for x in inventory.definitions(current) if x['name']==name);assert v.verify.tokens(other[f1['start']:f1['end']])==v.verify.tokens(current[f2['start']:f2['end']]);rec['exact_original_body']=True
v.write_json(w/'helper-reuse.json',reuse_records)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'full_original_os_port':True,'actual_selected_socket_bodies':nethelpers,'scope':'NULL socket, non-DTLS protocol; actual polling and receive failure'})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body='systime_t timeout=Frama_C_unsigned_int_interval(0,4294967295U);size_t size=Frama_C_unsigned_long_long_interval(0,SIZE_MAX);systemTicks=Frama_C_unsigned_int_interval(0,4294967295U);\n'
if task:body+='{CoapClientContext c;error_t e='+fn+'(NULL,timeout);'+ass('null',['e==ERROR_INVALID_PARAMETER',r'!\initialized(&c)'])+'}\n'
for mode in range(3):
 for event in ([0] if receive else [0,1]):
  body+='{CoapClientContext c;char data;size_t n;c.socket=NULL;c.transportProtocol=(CoapTransportProtocol)Frama_C_unsigned_int_interval('+(['0,1','3,2147483647','2147483648U,4294967295U'][mode])+');'
  if not receive:body+='c.event='+('0' if event==0 else 'Frama_C_unsigned_int_interval(1,4294967295U)')+';'
  if receive:body+='error_t e='+fn+'(&c,'+('NULL' if mode==0 else '&data' if mode==1 else '&c.response.length')+',size,'+('&n' if mode<2 else '&c.response.length')+');'
  else:body+='error_t e='+fn+'(&c,timeout);'
  terms=['e=='+('ERROR_TIMEOUT' if event==0 else 'ERROR_WAIT_CANCELED') if wait else 'e==ERROR_INVALID_PARAMETER',r'!\initialized(&c.state) && !\initialized(&c.timeout) && !\initialized(&data)']
  if receive:terms+=[(r'n==0 && \initialized(&n)' if mode<2 else r'c.response.length==0 && \initialized(&c.response.length)')]
  else:terms+=[r'c.event==0 && \initialized(&c.event)']+([r'!\initialized(&c.response.length)'] if wait else [r'c.response.length==0 && \initialized(&c.response.length)'])
  body+=ass('case'+str(mode)+'_'+str(event),terms)+'}\n'
if receive:body+='{static const CoapClientContext c={.socket=NULL,.transportProtocol=COAP_TRANSPORT_PROTOCOL_UDP};size_t n;error_t e='+fn+'((CoapClientContext*)&c,NULL,size,&n);'+ass('readonly',['e==ERROR_INVALID_PARAMETER',r'n==0 && \initialized(&n)'])+'}\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));extra|=reuse_inputs;before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rows=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rows);print(mode,collections.Counter(x['status'] for x in rows),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
