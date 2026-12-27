"""Investigate CoAP state/event effects on paths that do not invoke callbacks."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','no-invocation','synchronous'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'coap').mkdir(parents=True);target=run/'coap__coap_client_request.c/coapClientGetRequestMessage';profile=target.parent;fn='coapClientChangeRequestState';checked=args.scope!='baseline';A='newState==COAP_REQ_STATE_TRANSMIT';C='request->context';E=C+'[0 .. ('+A+'?0:-1)].event';active='(COAP_REQ_STATE_OBSERVE<=newState && newState<=COAP_REQ_STATE_CANCELED)';dep='indirect:request,indirect:newState,indirect:request->context,indirect:request->callback'
lines=[r' requires \valid_read(&request->context);',r' requires \initialized(&request->context);',r' requires request->context==\null || \object_pointer(request->context);',r' requires \valid(&request->state);',r' requires \valid_read(&request->callback);',r' requires \initialized(&request->callback);',' requires '+A+r' ==> \valid(&request->context->event);',r' requires request->callback==\null'+(';' if args.scope=='synchronous' else ' || !'+active+';'),r' terminates \true;',r' exits \false;',r' assigns \result \from \nothing;',' assigns request->state \\from newState,'+dep+';',' assigns '+E+' \\from '+dep+';',r' ensures \result==NO_ERROR;',r' ensures request->state==(newState==COAP_REQ_STATE_TRANSMIT && (\base_addr(&request->state)==\base_addr(&request->context->event) && \offset(&request->state)==\offset(&request->context->event)) ? TRUE : newState);',r' ensures \initialized(&request->state);',' ensures '+A+' ==> request->context->event==TRUE;',' ensures '+A+r' ==> \initialized(&request->context->event);']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for file in ['coap/coap_client_misc.c','coap/coap_client_misc.h']:
 old=(r/file).read_text();s=old
 if checked:
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+s[i:]
  if file.endswith('.c'):
   i=s.index('//Get the status of the request',s.index('error_t '+fn+'('));s=s[:i]+r'/*@ assert excluded_callback: \false; */'+'\n         '+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "coap/coap_client_misc.h"','#include "'+str(view/'coap/coap_client_misc.h')+'"');(view/file).write_text(s)
(view/'profile.h').write_text('#include "coap/coap_client.h"\n#include "'+str(view/'coap/coap_client_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='coap/coap_client_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'coap/coap_client_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define COAP_CLIENT_SUPPORT ENABLED' in macros and '#define _OS_PORT_NONE_H' in macros
entry=w/'entry.c';body=r'''CoapClientContext context;CoapClientRequest request;error_t result;
 request.context=&context;request.callback=NULL;
 CoapRequestState state=(CoapRequestState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=coapClientChangeRequestState(&request,state);
 /*@ assert synchronous: result==NO_ERROR && request.state==state; */
 /*@ assert event: state==COAP_REQ_STATE_TRANSMIT ==> context.event==TRUE; */
 /*@ assert untouched: !\initialized(&request.param) && !\initialized(&request.timeout) && !\initialized(&context.mutex); */
'''
if args.scope!='synchronous':
 for name,state in [('unused','0'),('init','1'),('transmit','2'),('receive','3'),('separate','4'),('other','(CoapRequestState)Frama_C_unsigned_long_long_interval(10,UINT32_MAX)')]:
  body+=' {\n CoapClientRequest another;another.context='+('&context' if name=='transmit' else 'NULL')+';another.callback=proofCallback;\n CoapRequestState next='+state+';\n result=coapClientChangeRequestState(&another,next);\n /*@ assert '+name+r': result==NO_ERROR && another.state==next && !\initialized(&another.param); */'+'\n }\n'
body=body.replace('CoapRequestState next=(CoapRequestState)Frama_C_unsigned_long_long_interval(10,UINT32_MAX);','CoapRequestState next=(CoapRequestState)Frama_C_unsigned_long_long_interval(10,UINT32_MAX);\n /*@ assert other_range: 10<=next && next<=UINT32_MAX; */')
body+=r' /*@ assert deliberately_false: \false; */'+'\n'
entry.write_text('#include "'+str(view/'coap/coap_client_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(COAP_REQ_STATE_OBSERVE==5 && COAP_REQ_STATE_CANCELED==9 && COAP_REQ_STATE_TRANSMIT==2,"Reviewed enum partitions");\nstatic error_t proofCallback(CoapClientContext *c,CoapClientRequest *q,CoapRequestStatus s,void *p){(void)c;(void)q;(void)s;(void)p;return ERROR_FAILURE;}\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('coap/coap_client_request.c')]=str(view/'coap/coap_client_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a.insert(a.index('-then'),'../Common/os_port_none.c')
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks']
eva_src=target/'eva/coapClientGetRequestMessage/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='coap/coap_client_misc.c'];chain=[fn,'osSetEvent','osAcquireMutex','osReleaseMutex']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(chain)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  helpers=list(a)
  for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]=','.join(chain[1:])
  helpers[helpers.index('-wp-report-json')+1]=str(w/'helper/report.json');helpers[helpers.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',helpers))
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=','.join(chain+['proofEvaGeneratedEntry']);c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in chain+['proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
