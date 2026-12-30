"""Secure connection allocation and setup through original implementation bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerOpenSecureConnection';source='modbus/modbus_server_security.c';profile=run/'modbus__modbus_server_security.c';template=fn;target=profile/fn;helpers=['tlsConnect'];tls=r.parent/'CycloneSSL/tls/tls.c'
spec=r"""/*@
 requires \valid(connection);
 requires \initialized(&connection->socket);
 requires connection->socket==\null || \object_pointer(connection->socket);
 requires \valid_read(&context->tlsInitCallback) && \initialized(&context->tlsInitCallback);
 requires context->tlsInitCallback==\null;
 requires \separated(context,connection);
 terminates \true; exits \false;
 assigns connection->tlsContext;
 allocates connection->tlsContext;
 frees \nothing;
 ensures \initialized(&connection->tlsContext);
 ensures connection->tlsContext==\null ==> \result==ERROR_OPEN_FAILED;
 ensures connection->tlsContext!=\null ==> \result==NO_ERROR;
 ensures connection->tlsContext!=\null ==> \valid(connection->tlsContext) && \initialized(connection->tlsContext);
 ensures connection->tlsContext!=\null ==> connection->tlsContext->entity==TLS_CONNECTION_END_SERVER;
 ensures connection->tlsContext!=\null ==> connection->tlsContext->versionMin==TLS_VERSION_1_2 && connection->tlsContext->versionMax==TLS_VERSION_1_3;
 ensures connection->tlsContext!=\null ==> connection->tlsContext->socketHandle==connection->socket;
 ensures connection->tlsContext!=\null ==> connection->tlsContext->txBufferMaxLen==MODBUS_SERVER_TLS_TX_BUFFER_SIZE && connection->tlsContext->rxBufferMaxLen==MODBUS_SERVER_TLS_RX_BUFFER_SIZE;
 ensures connection->tlsContext!=\null ==> connection->tlsContext->certVerifyParam==connection;
*/
"""
for rel in [source,source[:-1]+'h']:
 old=(r/rel).read_text();i=old.index('error_t '+fn+'(');aa=old.rfind('/*@',0,i);z=old.index('*/',aa)+2;s=old[:aa]+spec+old[i:] if not old[z:i].strip() else old[:i]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "modbus/modbus_server_security.h"','#include "'+str(view/'modbus/modbus_server_security.h')+'"');(view/rel).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "'+str(view/'modbus/modbus_server_security.h')+'"\n#include "tls/tls_misc.h"\n#include "tls/tls_cipher_suites.h"\n#include "tls/tls_ffdhe.h"\n#include "tls13/tls13_misc.h"\n#include "ecc/ec_misc.h"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED || DTLS_SUPPORT != DISABLED || TLS_TICKET_SUPPORT != DISABLED\n#error Recorded TLS enabled DTLS and tickets disabled profile required\n#endif\n')
mapping={tls:['tlsInit','tlsSetVersion','tlsSetConnectionEnd','tlsSetSocketCallbacks','tlsSetBufferSize','tlsSetCertificateVerifyCallback'],r.parent/'CycloneCRYPTO/pkc/dh.c':['dhInit','dhInitParameters'],r.parent/'CycloneCRYPTO/pkc/rsa.c':['rsaInitPublicKey'],r.parent/'CycloneCRYPTO/mpi/mpi.c':['mpiInit'],r.parent/'CycloneCRYPTO/ecc/ecdh.c':['ecdhInit'],r.parent/'CycloneCRYPTO/ecc/ec.c':['ecInitPrivateKey','ecInitPublicKey'],r.parent/'CycloneCRYPTO/ecc/ec_misc.c':['ecScalarSetInt']}
mapping.update({r.parent/'CycloneSSL/tls13/tls13_misc.c':['tls13IsGroupSupported','tls13IsFfdheGroupSupported','tls13IsEcdheGroupSupported','tls13IsMlkemGroupSupported','tls13IsHybridGroupSupported'],r.parent/'CycloneSSL/tls/tls_misc.c':['tlsGetCurve']})
helpers=[];parts=[]
for src,names in mapping.items():
 text=src.read_text()
 for name in names:
  f=next(x for x in inventory.definitions(text) if x['name']==name);body=text[f['start']:f['end']]
  if name=='ecScalarSetInt':body=body.replace('   for(i = 1;',r"""   /*@ loop invariant 1<=i<=n;
       loop invariant \forall integer k; 1<=k<i ==> a[k]==0 && \initialized(&a[k]);
       loop assigns i,a[1 .. n-1]; loop variant n-i; */
   for(i = 1;""")
  parts.append(body);helpers.append(name)
helperunit=view/'setup.c';helperunit.write_text('#include "'+str(profileh)+'"\n'+'\n'.join(parts)+'\n')
unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(helperunit)+'"\n#include "'+str(view/source)+'"\n#undef TRACE_LEVEL\n#include "'+str(r.parent/'CycloneCRYPTO/ecc/ec_curves.c')+'"\n#undef TRACE_LEVEL\n#include "'+str(r.parent/'CycloneCRYPTO/encoding/oid.c')+'"\n#undef TRACE_LEVEL\n#include "'+str(r.parent/'Common/os_port_none.c')+'"\n');helpers+=['osAllocMem','ecGetCurve','oidComp']
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;an[-1]=str(unit);joined=subprocess.check_output(an,text=True);audit=[]
for src,names in list(mapping.items())+[(r/source,[fn])]:
 an[-1]=str(src);separate=subprocess.check_output(an,text=True)
 for name in names:
  f1=next(x for x in inventory.definitions(joined) if x['name']==name);f2=next(x for x in inventory.definitions(separate) if x['name']==name);assert v.verify.tokens(joined[f1['start']:f1['end']])==v.verify.tokens(separate[f2['start']:f2['end']]);audit.append(name)
v.write_json(w/'source-audit.json',{'native_amalgamation_body_identity':audit,'full_original_os_port':True,'tls_enabled':True,'dtls_enabled':False,'group_selection_boundary':'original group-support and OID lookup bodies, immutable original curve data; no group arithmetic called'})
body=''
for mode in range(2):
 body+='{ModbusServerContext server;ModbusClientConnection c;Socket socket;server.tlsInitCallback=NULL;c.socket='+('NULL' if mode==0 else '&socket')+';error_t e='+fn+'(&server,&c);\n'
 for i,term in enumerate([r'\initialized(&c.tlsContext)','c.tlsContext==NULL ==> e==ERROR_OPEN_FAILED','c.tlsContext!=NULL ==> e==NO_ERROR',r'!\initialized(&c.state)']):body+='/*@ assert case'+str(mode)+'_'+str(i)+': '+term+'; */\n'
 body+='}\n'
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
