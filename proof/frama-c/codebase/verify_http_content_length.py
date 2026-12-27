"""Investigate HTTP Content-Length conversion and the chunked bypass."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['general','bypass'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'http').mkdir(parents=True);fn='httpClientParseContentLengthField';profile=run/'http__http_client_misc.c';target=profile/fn
spec=r'''/*@
 requires \valid_read(&context->chunkedEncoding);
 requires \initialized(&context->chunkedEncoding);
'''+(r' requires context->chunkedEncoding!=0;'+'\n' if args.scope=='bypass' else '')+r''' terminates \true;
 exits \false;
 behavior bypass:
  assumes context->chunkedEncoding!=0;
  assigns \result \from indirect:context,indirect:context->chunkedEncoding;
  ensures \result==NO_ERROR;
 behavior parse:
  assumes context->chunkedEncoding==0;
  requires \valid(&context->bodyLen);
  requires valid_read_string(value);
  requires \initialized(value+(0 .. strlen(value)));
  assigns context->bodyLen \from indirect:context,indirect:context->chunkedEncoding,indirect:value[0 .. strlen(value)];
  assigns __fc_errno \from __fc_errno,indirect:context,indirect:context->chunkedEncoding,indirect:value[0 .. strlen(value)];
  assigns \result \from indirect:context,indirect:context->chunkedEncoding,indirect:value[0 .. strlen(value)];
  ensures \initialized(&context->bodyLen);
  ensures \result==NO_ERROR || \result==ERROR_INVALID_SYNTAX;
 complete behaviors;
 disjoint behaviors;
*/
'''
for name in ['http/http_client_misc.c','http/http_client_misc.h']:
 old=(r/name).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];
 if name.endswith('.c') and args.scope=='bypass':
  mark='      //Retrieve the length of the body';assert s.count(mark)==1;s=s.replace(mark,r'      /*@ assert excluded_conversion: \false; */'+'\n'+mark)
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "http/http_client_misc.h"','#include "'+str(view/'http/http_client_misc.h')+'"');(view/name).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include <errno.h>\n'+'#include "http/http_client.h"\n#include "'+str(view/'http/http_client_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='http/http_client_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'http/http_client_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define HTTP_CLIENT_SUPPORT ENABLED' in macros
entry=w/'entry.c';body=r'''HttpClientContext context;error_t error;
 context.chunkedEncoding=Frama_C_interval(1,2147483647);
 error=httpClientParseContentLengthField(&context,(const char*)0);
 /*@ assert positive_return: error==NO_ERROR; */
 /*@ assert untouched_body: !\initialized(&context.bodyLen); */
 context.chunkedEncoding=Frama_C_interval(-2147483647-1,-1);
 error=httpClientParseContentLengthField(&context,(const char*)0);
 /*@ assert negative_return: error==NO_ERROR; */
 /*@ assert metadata: !\initialized(&context.state) && !\initialized(&context.netContext); */
'''
if args.scope=='general':body+=r'''context.chunkedEncoding=0;
 char digits[4]={'1','2','3',0};
 error=httpClientParseContentLengthField(&context,digits);
 /*@ assert parsed_return: error==NO_ERROR || error==ERROR_INVALID_SYNTAX; */
 /*@ assert initialized_body: \initialized(&context.bodyLen); */
 context.chunkedEncoding=0;
 error=httpClientParseContentLengthField(&context,"");
 /*@ assert empty_result: error==NO_ERROR; */
'''
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'http/http_client_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('http/http_client_misc.c')]=str(view/'http/http_client_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-wp-no-init-const')]='-wp-init-const';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'): ];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
