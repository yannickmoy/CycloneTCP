"""Verify initializer memory safety, counter update, initialization, frames and termination."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','general'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='netInitRand';checked=args.scope=='general'
spec=r'''/*@
 requires \valid(&context->randState);
 requires \initialized(&context->randState.counter);
 requires \valid_read(context->randSeed+(0 .. 9));
 requires \initialized(context->randSeed+(0 .. 9));
 requires \valid_read(&context->interfaces);
 requires \initialized(&context->interfaces);
 requires \object_pointer(context->interfaces);
 requires \valid_read(&context->interfaces[0].eui64);
 requires \initialized(context->interfaces[0].eui64.b+(0 .. 7));
 terminates \true;
 exits \false;
 assigns context->randState.counter \from context->randState.counter,indirect:context;
 assigns context->randState.s[0 .. 35] \from context->randState.counter,
   context->randSeed[0 .. 9],context->interfaces[0].eui64.b[0 .. 7],
   indirect:context,indirect:context->interfaces;
 ensures context->randState.counter==(\old(context->randState.counter)+1)%65536;
 ensures \initialized(&context->randState.counter);
 ensures \initialized(context->randState.s+(0 .. 35));
*/
'''
files=['core/net_misc.c','core/net_misc.h','core/net.h'];redirects=['core/net.h','core/net_misc.h']
for file in files:
 old=(r/file).read_text();s=old
 if checked and file in ['core/net_misc.c','core/net_misc.h']:
  i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+(spec if file.endswith('.c') else '')+s[i:]
 if checked and file=='core/net_misc.c':
  start=s.index('void '+fn+'(');end=s.index('uint32_t netGenerateRand(',start);part=s[start:end]
  positions=[(0,10,'state->s[0 .. 9]'),(0,10,'state->s[12 .. 21]'),(11,22,'state->s[11 .. 21]'),(0,1152,'state->s[0 .. 35]')]
  loops=list(re.finditer(r'   for\(i = (?:0|11); i < (?:10|22|\(4 \* 288\)); i\+\+\)',part));assert len(loops)==4
  for m,(lo,hi,frame) in reversed(list(zip(loops,positions))):
   annotation='   /*@ loop invariant '+str(lo)+'<=i<='+str(hi)+r'; loop invariant \initialized(&i);'+r' loop invariant \initialized(state->s+(0 .. 35));'+'\n'
   if frame=='state->s[12 .. 21]':annotation+=r'       loop invariant \initialized(iv+(0 .. 9));'+'\n'
   annotation+='       loop assigns i,'+frame+'; loop variant '+str(hi)+'-i; */\n';part=part[:m.start()]+annotation+part[m.start():]
  s=s[:start]+part+s[end:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for header in redirects:s=s.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 (view/file).write_text(s)
(view/'profile.h').write_text(''.join('#include "'+str(view/header)+'"\n' for header in ['core/net.h','core/net_misc.h']))
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/net_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/net_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''NetContext context;NetInterface iface;
 context.interfaces=&iface;
 context.randState.counter=(uint16_t)Frama_C_interval(0,UINT16_MAX);
 uint16_t old_counter=context.randState.counter;
'''
for j in range(10):body+='context.randSeed['+str(j)+']=(uint8_t)Frama_C_interval(0,UINT8_MAX);\n'
for j in range(8):body+='iface.eui64.b['+str(j)+']=(uint8_t)Frama_C_interval(0,UINT8_MAX);\n'
body+=r'''netInitRand(&context);
 /*@ assert increment: context.randState.counter==(old_counter+1)%65536; */
 /*@ assert state_initialized: \initialized(context.randState.s+(0 .. 35)); */
 /*@ assert entropy_unwritten: !\initialized(&context.entropy); */
 /*@ assert running_unwritten: !\initialized(&context.running); */
 /*@ assert count_unwritten: !\initialized(&context.numInterfaces); */
 /*@ assert seed_suffix_unwritten: !\initialized(&context.randSeed[10]); */
 /*@ assert deliberately_false: \false; */
'''
entry.write_text('#include "'+str(view/'core/net_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(NET_RAND_SEED_SIZE>10 && sizeof(Eui64)==8,"Reviewed seed prefix and identifier extent");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'core/net_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];chain=[fn,'netGenerateRandBit']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(chain)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
strategy=w/'helper-strategy.c';strategy.write_text(r'/*@ \wp::strategy InitBit: SMT, \tactic("Wp.split", \incontext(p: ((x == 0) || (x == 1))), \select(p), \children(SMT)); */'+'\n')
extra={wp_src,eva_src,entry,pathlib.Path(__file__),strategy,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  helpers=list(a);helpers.insert(helpers.index('-then'),str(strategy));helpers+=['-wp-strategy','InitBit'];helpers[helpers.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5'
  for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]='netGenerateRandBit'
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
