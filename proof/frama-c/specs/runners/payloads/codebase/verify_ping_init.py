"""Investigate ping initialization using the actual private default context and checked annotation-only views."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='pingInit';view=w/'view';view.mkdir()
spec=r'''/*@
 requires context!=\null ==> \valid(context);
 requires context!=\null ==> \initialized(&netDefaultContext);
 requires context!=\null ==> (netDefaultContext==\null || \object_pointer(netDefaultContext));
 terminates \true;
 exits \false;
 behavior null_context:
  assumes context==\null;
  assigns \nothing;
 behavior reset:
  assumes context!=\null;
  assigns ((unsigned char *)context)[0..sizeof(PingContext)-1] \from netDefaultContext,indirect:context;
  ensures \initialized(context);
  ensures context->netContext==\old(netDefaultContext);
  ensures context->timeout==PING_DEFAULT_TIMEOUT;
  ensures context->interface==\null && context->socket==\null;
  ensures context->dataPayloadSize==0 && context->identifier==0 && context->sequenceNumber==0;
  ensures context->timestamp==0 && context->rtt==0;
  ensures \forall integer k;0<=k<PING_BUFFER_SIZE ==> context->buffer[k]==0;
 complete behaviors;
 disjoint behaviors;
*/'''
def replace(s,fn,prefix,new):
 i=s.index(prefix+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+new+'\n'+s[i:]
for file in ['core/net.c','core/ping.c','core/ping.h']:
 old=(r/file).read_text();s=old
 if not args.baseline:s=replace(s,'netGetDefaultContext','NetContext *','') if file=='core/net.c' else replace(s,'pingInit','void ',spec)
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file=='core/ping.c':s=s.replace('#include "core/ping.h"',f'#include "{view/"ping.h"}"')
 (view/pathlib.Path(file).name).write_text(s)
unit=w/'unit.c';unit.write_text(f'#include "{view/"net.c"}"\n#undef TRACE_LEVEL\n#include "{view/"ping.c"}"\n');originalunit=w/'original-unit.c';originalunit.write_text('#include "core/net.c"\n#undef TRACE_LEVEL\n#include "core/ping.c"\n');native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]=str(originalunit);old=subprocess.check_output(native,cwd=r);native[-1]=str(unit);new=subprocess.check_output(native,cwd=r);assert old==new
import inventory
checks=[]
for file,name in [('core/ping.c','pingInit'),('core/net.c','netGetDefaultContext')]:
 native[-1]=file;s=subprocess.check_output(native,cwd=r).decode();merged=new.decode();ss=next(x for x in inventory.definitions(s) if x['name']==name);mm=next(x for x in inventory.definitions(merged) if x['name']==name);assert v.verify.tokens(s[ss['start']:ss['end']])==v.verify.tokens(merged[mm['start']:mm['end']]);checks.append(name)
v.write_json(w/'native.json',{'amalgamation_preprocessing_identical':True,'separate_bodies_identical':checks,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';entry.write_text(f'''#include "{unit}"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {{
 PingContext output;NetContext ctx;netDefaultContext=&ctx;
 pingInit(NULL);
 /*@ assert unused: !\\initialized(&ctx.mutex) && !\\initialized(&output.timeout); */
 pingInit(&output);
 /*@ assert normal: output.netContext==&ctx && output.timeout==PING_DEFAULT_TIMEOUT; */
 /*@ assert cleared: output.interface==\\null && output.socket==\\null && output.dataPayloadSize==0 && output.identifier==0 && output.sequenceNumber==0 && output.timestamp==0 && output.rtt==0; */
 /*@ assert bytes: \\forall integer k;0<=k<PING_BUFFER_SIZE ==> output.buffer[k]==0; */
 /*@ assert initialized: \\initialized(&output); */
 /*@ assert default_context_unread: !\\initialized(&ctx.mutex); */
 static const NetContext readonly_context={{0}};netDefaultContext=(NetContext *)&readonly_context;output.identifier=17;
 pingInit(&output);
 /*@ assert readonly: output.netContext==&readonly_context && output.identifier==0; */
 netDefaultContext=NULL;output.timeout=UINT32_MAX;pingInit(&output);
 /*@ assert null_default: output.netContext==\\null && output.timeout==PING_DEFAULT_TIMEOUT; */
 netDefaultContext=(&ctx)+1;pingInit(&output);
 /*@ assert one_past_default: output.netContext==(&ctx)+1 && output.timeout==PING_DEFAULT_TIMEOUT; */
 /*@ assert deliberately_false: output.timeout==17; */
}}
''')
src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(unit);a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
if not args.baseline:a[a.index('-then'):a.index('-then')]=['-inline-calls','netGetDefaultContext']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-alias-vars','netDefaultContext','-wp-print']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
if not args.baseline:ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','netGetDefaultContext']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns']
extra={src,eva_src,entry,unit,originalunit,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if not args.baseline:
  c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode in ['eva','combined'] and (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'netGetDefaultContext','proofEvaGeneratedEntry']];v.write_json(w/mode/'result.json',{'checks':rs});print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if mode!='eva' and (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
