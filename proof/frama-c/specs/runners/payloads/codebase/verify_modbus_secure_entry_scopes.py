"""Secure connection entry rejection through the original tlsConnect body."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--null-send-scope',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerEstablishSecureConnection';source='modbus/modbus_server_security.c';profile=run/'modbus__modbus_server_security.c';template=fn;target=profile/fn;helpers=['tlsConnect'];tls=r.parent/'CycloneSSL/tls/tls.c'
spec=r'''/*@
 requires \valid_read(&connection->tlsContext) && \initialized(&connection->tlsContext);
 requires T!=\null ==> \object_pointer(T) && \valid_read(T);
 requires T!=\null ==> \initialized(&T->socketSendCallback);
 requires T!=\null && T->socketSendCallback!=\null ==> \valid_function(T->socketSendCallback) && \initialized(&T->socketReceiveCallback);
 requires T!=\null && T->socketSendCallback!=\null && T->socketReceiveCallback!=\null ==> \valid_function(T->socketReceiveCallback) && \initialized(&T->prngAlgo);
 requires T!=\null && T->socketSendCallback!=\null && T->socketReceiveCallback!=\null && T->prngAlgo!=\null ==> \object_pointer(T->prngAlgo) && \initialized(&T->prngContext) && T->prngContext==\null;
 terminates \true; exits \false;
 behavior no_tls:
 assumes T==\null;
 assigns \result \from indirect:connection,indirect:T;
 ensures \result==ERROR_INVALID_PARAMETER;
 behavior missing_configuration:
 assumes T!=\null;
 assigns \result \from indirect:connection,indirect:T,indirect:T->socketSendCallback,indirect:T->socketReceiveCallback,indirect:T->prngAlgo,indirect:T->prngContext;
 ensures \result==ERROR_NOT_CONFIGURED;
 complete behaviors; disjoint behaviors;
*/
'''
spec=re.sub(r'\bT\b','connection->tlsContext',spec)
if args.null_send_scope:
 spec=r"""/*@
 requires \valid_read(&connection->tlsContext) && \initialized(&connection->tlsContext);
 requires connection->tlsContext!=\null ==> \object_pointer(connection->tlsContext) && \valid_read(connection->tlsContext);
 requires connection->tlsContext!=\null ==> \initialized(&connection->tlsContext->socketSendCallback) && connection->tlsContext->socketSendCallback==\null;
 terminates \true; exits \false;
 behavior no_tls:
 assumes connection->tlsContext==\null;
 assigns \result \from indirect:connection,indirect:connection->tlsContext;
 ensures \result==ERROR_INVALID_PARAMETER;
 behavior missing_configuration:
 assumes connection->tlsContext!=\null;
 assigns \result \from indirect:connection,indirect:connection->tlsContext,indirect:connection->tlsContext->socketSendCallback;
 ensures \result==ERROR_NOT_CONFIGURED;
 complete behaviors; disjoint behaviors;
*/
"""
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');aa=old.rfind('/*@',0,i);z=old.index('*/',aa)+2;s=old[:aa]+spec+old[i:] if not old[z:i].strip() else old[:i]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_server_security.h"','#include "'+str(view/'modbus/modbus_server_security.h')+'"');(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_security.h')+'"\n#include "tls/tls_handshake.h"\n#include "tls/tls_misc.h"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || DTLS_SUPPORT != DISABLED\n#error Recorded TLS enabled DTLS disabled profile required\n#endif\n')
s=tls.read_text();f=next(x for x in inventory.definitions(s) if x['name']=='tlsConnect');body=s[f['start']:f['end']];mark='#if (DTLS_SUPPORT == ENABLED)';assert body.count(mark)==1;body=body.replace(mark,r'/*@ assert excluded_handshake: \false; */'+'\n'+mark);helperunit=view/'tls_connect.c';helperunit.write_text('#include "'+str(profileh)+'"\n'+body+'\n');unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(helperunit)+'"\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for name in helpers+[fn]:
 an[-1]=str(tls) if name=='tlsConnect' else source;separate=subprocess.check_output(an,text=True);f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'tls_enabled':True,'dtls_enabled':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
callbacks='static error_t sendCallback(TlsSocketHandle h,const void *p,size_t n,size_t *w,uint_t f){return ERROR_FAILURE;}\nstatic error_t recvCallback(TlsSocketHandle h,void *p,size_t n,size_t *w,uint_t f){return ERROR_FAILURE;}\n'
body='{ModbusClientConnection c;c.tlsContext=NULL;error_t e='+fn+'(&c);'+ass('null',['e==ERROR_INVALID_PARAMETER',r'!\initialized(&c.state)'])+'}\n'
for mode in ([0] if args.null_send_scope else range(4)):
 body+='{ModbusClientConnection c;TlsContext t;PrngAlgo algo;c.tlsContext=&t;t.socketSendCallback='+('NULL' if mode==0 else 'sendCallback')+';'
 if mode>0:body+='t.socketReceiveCallback='+('NULL' if mode==1 else 'recvCallback')+';'
 if mode>1:body+='t.prngAlgo='+('NULL' if mode==2 else '&algo')+';'
 if mode==3:body+='t.prngContext=NULL;'
 body+='error_t e='+fn+'(&c);'+ass('missing'+str(mode),['e==ERROR_NOT_CONFIGURED',r'!\initialized(&c.state) && !\initialized(&t.state) && !\initialized(&algo)']+([r'!\initialized(&t.socketReceiveCallback)'] if mode==0 else [r'!\initialized(&t.prngAlgo)'] if mode==1 else [r'!\initialized(&t.prngContext)'] if mode==2 else []))+'}\n'
body+='{static const TlsContext t={.socketSendCallback=sendCallback,.socketReceiveCallback=recvCallback,.prngAlgo=NULL};static const ModbusClientConnection c={.tlsContext=(TlsContext*)&t};error_t e='+fn+'((ModbusClientConnection*)&c);'+ass('readonly',['e==ERROR_NOT_CONFIGURED'])+'}\n'
if args.null_send_scope:body=body.replace('.socketSendCallback=sendCallback,.socketReceiveCallback=recvCallback,.prngAlgo=NULL','.socketSendCallback=NULL')
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry=w/'entry.c';entry.write_text('#include "'+str(unit)+'"\n#include <__fc_builtin.h>\n'+callbacks+'void proofEvaGeneratedEntry(void){\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a[a.index('-wp-no-init-const')]='-wp-init-const';a[a.index('-wp-fct')+1]=fn;a[a.index('-rte-initialized')+1]=fn
if '-wp-model' in a:i=a.index('-wp-model');del a[i:i+2]
a+=['-wp-no-filter-init','-wp-print','-wp-model','Typed']
eva_src=target/('eva/'+template+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-rte-select')+1]=fn;ev[ev.index('-rte-initialized')+1]=fn;ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
if helpers:
 a[a.index('-then'):a.index('-then')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls',','.join(helpers),'-generated-spec-mode','safe']
a=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(profileh) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={unit,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
