"""Certificate callback entry paths without an extension iteration."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'modbus').mkdir(parents=True);fn='modbusServerParseCertificate';source='modbus/modbus_server_security.c';profile=run/'modbus__modbus_server_security.c';template=fn;target=profile/fn;helpers=[]
spec=r"""/*@
 requires param==\null || \object_pointer((ModbusClientConnection*)param);
 requires pathLen==0 ==> \valid_read(&certInfo->tbsCert.extensions.raw.value) && \valid_read(&certInfo->tbsCert.extensions.raw.length);
 requires pathLen==0 ==> \initialized(&certInfo->tbsCert.extensions.raw.value) && \initialized(&certInfo->tbsCert.extensions.raw.length);
 requires pathLen==0 ==> certInfo->tbsCert.extensions.raw.length==0 && (certInfo->tbsCert.extensions.raw.value==\null || \object_pointer(certInfo->tbsCert.extensions.raw.value));
 terminates \true; exits \false;
 assigns \result \from indirect:pathLen,indirect:certInfo,indirect:certInfo->tbsCert.extensions.raw.length,indirect:certInfo->tbsCert.extensions.raw.value;
 ensures \result==ERROR_UNKNOWN_CA;
*/
"""
old=(r/source).read_text();i=old.index('error_t '+fn+'(');aa=old.rfind('/*@',0,i);z=old.index('*/',aa)+2;assert not old[z:i].strip();s=old[:aa]+spec+old[i:];f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];mark='      while(length > 0)';assert body.count(mark)==1;body=body.replace(mark,r'      /*@ loop invariant length==0; loop assigns length,data,n,extension; loop variant 0; */'+'\n'+mark);mark='         //Each extension';assert body.count(mark)==1;body=body.replace(mark,r'         /*@ assert excluded_extension: \false; */'+'\n'+mark);s=s[:f['body_start']]+body+s[f['end']:];assert v.verify.tokens(old)==v.verify.tokens(s);(view/source).write_text(s)
profileh=view/'profile.h';profileh.write_text('#include "core/net.h"\n#include "modbus/modbus_server.h"\n#include "modbus/modbus_server_security.h"\n#if MODBUS_SERVER_TLS_SUPPORT != ENABLED\n#error Recorded TLS enabled profile required\n#endif\n');unit=w/'unit.c';unit.write_text('#include "'+str(profileh)+'"\n#include "'+str(view/source)+'"\n')
an=shlex.split((profile/'native-command.txt').read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];old=subprocess.check_output(an);an[-1]=str(view/source);new=subprocess.check_output(an);assert old==new;v.write_json(w/'source-audit.json',{'complete_native_preprocessing_identity':True,'tls_enabled':True,'target_has_header_declaration':False})
def ass(tag,terms):return ''.join('/*@ assert '+tag+'_'+str(i)+': '+term+'; */\n' for i,term in enumerate(terms))
body=''
for lo,hi in [(1,2147483647),(2147483648,4294967295)]:
 body+='{uint_t n=Frama_C_unsigned_int_interval('+str(lo)+'U,'+str(hi)+'U);error_t e='+fn+'(NULL,NULL,n,NULL);'+ass('nonleaf_'+str(lo),['e==ERROR_UNKNOWN_CA'])+'}\n'
body+='{X509CertInfo cert;ModbusClientConnection c;TlsContext t;error_t e='+fn+'(&t,&cert,1,&c);'+ass('unread',['e==ERROR_UNKNOWN_CA',r'!\initialized(&cert) && !\initialized(&c) && !\initialized(&t)'])+'}\n'
for kind in range(3):
 body+='{X509CertInfo cert;ModbusClientConnection c;uint8_t data;cert.tbsCert.extensions.raw.length=0;cert.tbsCert.extensions.raw.value='+('NULL' if kind==0 else '&data' if kind==1 else '&data+1')+';error_t e='+fn+'(NULL,&cert,0,&c);'+ass('empty_'+str(kind),['e==ERROR_UNKNOWN_CA',r'!\initialized(&c) && !\initialized(&data)',r'!\initialized(&cert.tbsCert.version)', 'cert.tbsCert.extensions.raw.length==0'])+'}\n'
body+='{static const X509CertInfo cert={0};static const ModbusClientConnection c={0};error_t e='+fn+'(NULL,&cert,0,(void*)&c);'+ass('readonly',['e==ERROR_UNKNOWN_CA'])+'}\n'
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
