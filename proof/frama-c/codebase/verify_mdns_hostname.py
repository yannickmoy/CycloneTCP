"""Investigate bounded mDNS hostname renaming with unchanged library models."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--init-const',action='store_true');p.add_argument('--scope',choices=['general','no-suffix'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'mdns').mkdir(parents=True);target=run/'mdns__mdns_responder_misc.c/mdnsResponderChangeHostname';profile=target.parent;fn='mdnsResponderChangeHostname';name='context->hostname';length='strlen(&'+name+'[0])'
lines=[r' requires \valid(context->hostname+(0 .. MDNS_RESPONDER_MAX_HOSTNAME_LEN));',' requires 0<='+length+'<=MDNS_RESPONDER_MAX_HOSTNAME_LEN;',r' requires \initialized(context->hostname+(0 .. strlen(&context->hostname[0])));']
if args.scope=='no-suffix':lines+=[' requires '+length+"==0 || context->hostname[strlen(&context->hostname[0])-1]<'0' || context->hostname[strlen(&context->hostname[0])-1]>'9';"]
lines += [r' terminates \true;',r' exits \false;',r' assigns context->hostname[0 .. MDNS_RESPONDER_MAX_HOSTNAME_LEN] \from context->hostname[0 .. strlen(&context->hostname[0])],indirect:context,indirect:context->hostname[0 .. strlen(&context->hostname[0])];',' ensures 0<='+length+'<=MDNS_RESPONDER_MAX_HOSTNAME_LEN;',r' ensures \initialized(context->hostname+(0 .. strlen(&context->hostname[0])));']
if args.scope=='no-suffix':lines += [r' ensures strlen(&context->hostname[0])==(\old(strlen(&context->hostname[0]))<=NET_MAX_HOSTNAME_LEN-1?\old(strlen(&context->hostname[0]))+1:\old(strlen(&context->hostname[0])));',r' ensures \forall integer j;0<=j<\old(strlen(&context->hostname[0])) ==> context->hostname[j]==\old(context->hostname[j]);']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
loop=r'''/*@
 loop invariant 0<=i<=n<=MDNS_RESPONDER_MAX_HOSTNAME_LEN;
 loop invariant n==strlen(&context->hostname[0]);
 loop invariant \initialized(&i) && \initialized(&n);
 loop invariant \initialized(context->hostname+(0 .. n));
'''+(' loop invariant i==n;\n' if args.scope=='no-suffix' else '')+r''' loop assigns i;
 loop variant i;
 */
   '''
for file in ['mdns/mdns_responder_misc.c','mdns/mdns_responder_misc.h']:
 old=(r/file).read_text();s=old;i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+s[i:]
 if file.endswith('.c'):
  mark='   for(i = n; i > 0; i--)';assert s.count(mark)==1;s=s.replace(mark,'   '+loop+mark.lstrip())
  mark='      while((i + m) < n)';assert s.count(mark)==1;s=s.replace(mark,'      /*@ loop invariant 0<=i<=n<=MDNS_RESPONDER_MAX_HOSTNAME_LEN; loop assigns i,context->hostname[0 .. MDNS_RESPONDER_MAX_HOSTNAME_LEN]; loop variant n-i; */\n'+mark)
  if args.scope=='no-suffix':
   i=s.index('//Retrieve the number at the end of the name',s.index('void '+fn+'('));s=s[:i]+r'/*@ assert excluded_numeric_suffix: \false; */'+'\n      '+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "mdns/mdns_responder_misc.h"','#include "'+str(view/'mdns/mdns_responder_misc.h')+'"');(view/file).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "mdns/mdns_responder.h"\n#include "'+str(view/'mdns/mdns_responder_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='mdns/mdns_responder_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'mdns/mdns_responder_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define MDNS_RESPONDER_SUPPORT ENABLED' in macros and '#define MDNS_RESPONDER_MAX_HOSTNAME_LEN 32' in macros
entry=w/'entry.c';body='MdnsResponderContext context;\n'
for n in range(33):
 body+='context.hostname[0]=0;'+''.join("context.hostname["+str(i)+"]='A';" for i in range(n))+'context.hostname['+str(n)+']=0;'+fn+'(&context);\n'
 body+='/*@ assert bounds_'+str(n)+': 0<=strlen(&context.hostname[0])<=MDNS_RESPONDER_MAX_HOSTNAME_LEN; */\n'
body+=r"/*@ assert unchanged_metadata: !\initialized(&context.state) && !\initialized(&context.interface); */"+'\n'
body+='context.hostname[0]=0;'+fn+'(&context);\n'+r"/*@ assert empty: context.hostname[0]=='2' && context.hostname[1]==0; */"+'\n'
if args.scope=='general':
 body+="context.hostname[0]='A';context.hostname[1]='9';context.hostname[2]=0;"+fn+'(&context);\n'+r"/*@ assert nine: context.hostname[0]=='A' && context.hostname[1]=='1' && context.hostname[2]=='0' && context.hostname[3]==0; */"+'\n'
body+=r'/*@ assert deliberately_false: \false; */'+'\n';entry.write_text('#include "'+str(view/'mdns/mdns_responder_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('mdns/mdns_responder_misc.c')]=str(view/'mdns/mdns_responder_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
if args.init_const:a[a.index('-wp-no-init-const')]='-wp-init-const'
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
