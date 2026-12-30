"""Check argument handling, bounded byte copy, frames and initializer composition."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__)
for flag in ['run','initializer-run','out']:p.add_argument('--'+flag,type=pathlib.Path,required=True)
p.add_argument('--scope',choices=['baseline','general','invalid'],required=True);args=p.parse_args();run=args.run.resolve();init=args.initializer_run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='netSeedRand';checked=args.scope!='baseline';active=r'(context!=\null && seed!=\null && length>0)';prefix='(length<NET_RAND_SEED_SIZE?length:NET_RAND_SEED_SIZE)';lines=[]
if args.scope=='invalid':lines=[' requires !'+active+';']
else:
 req=[r'\valid_read(context)',r'\valid(context->randSeed+(0 .. NET_RAND_SEED_SIZE-1))',r'\valid(&context->randState)',r'\initialized(&context->randState.counter)',r'\initialized(&context->running)',r'\valid_read(seed+(0 .. '+prefix+'-1))',r'\initialized(seed+(0 .. '+prefix+'-1))',r'\initialized(&context->interfaces)',r'\object_pointer(context->interfaces)',r'\valid_read(&context->interfaces[0].eui64)',r'\initialized(context->interfaces[0].eui64.b+(0 .. 7))']
 lines=[' requires '+active+' ==> '+item+';' for item in req]
lines += [r' terminates \true;',r' exits \false;',r' assigns \result \from indirect:context,indirect:seed,indirect:length;']
if args.scope!='invalid':
 region='context[0 .. ('+active+'?0:-1)]';seed_region='seed[0 .. ('+active+'?'+prefix+':0)-1]';count_region=region+'.randState.counter';rand_region=region+'.randSeed[0 .. NET_RAND_SEED_SIZE-1]';state_region=region+'.randState.s[0 .. 35]';eui='context->interfaces[0 .. ('+active+'?0:-1)].eui64.b[0 .. 7]';deps=['indirect:context','indirect:seed','indirect:length']
 lines+=[' assigns '+rand_region+' \\from '+','.join([seed_region]+deps)+';',' assigns '+count_region+' \\from '+','.join([count_region]+deps)+';',' assigns '+state_region+' \\from '+','.join([seed_region,count_region,eui]+deps+['indirect:'+region+'.interfaces'])+';']
lines+=[' ensures !'+active+r' ==> \result==ERROR_INVALID_PARAMETER;']
if args.scope!='invalid':
 lines+=[' ensures '+active+r' ==> \result==NO_ERROR;',' ensures '+active+r' ==> \initialized(context->randSeed+(0 .. NET_RAND_SEED_SIZE-1));',' ensures '+active+r' ==> \initialized(context->randState.s+(0 .. 35));',' ensures '+active+r' ==> \initialized(&context->randState.counter);',' ensures '+active+r' ==> context->randState.counter==(\old(context->randState.counter)+1)%65536;']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n';loop=r'''/*@
 loop invariant 0<=i<=NET_RAND_SEED_SIZE;
 loop invariant 0<=j<=i && j<length;
 loop invariant \initialized(&i) && \initialized(&j);
 loop invariant \initialized(context->randSeed+(0 .. i-1));
 loop invariant \initialized(seed+(0 .. (length<NET_RAND_SEED_SIZE?length:NET_RAND_SEED_SIZE)-1));
 loop invariant \initialized(context->interfaces[0].eui64.b+(0 .. 7));
 loop assigns i,j,context->randSeed[0 .. NET_RAND_SEED_SIZE-1];
 loop variant NET_RAND_SEED_SIZE-i;
 */
   '''
files=['core/net.c','core/net.h','core/net_misc.c','core/net_misc.h'];redirects=['core/net.h','core/net_misc.h']
for file in files:
 old=(r/file).read_text();s=old
 if checked and file in ['core/net_misc.c','core/net_misc.h']:
  s=(init/'view'/file).read_text()
  for header in redirects:s=s.replace(str(init/'view'/header),header)
 if checked and file in ['core/net.c','core/net.h']:
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+s[i:]
 if checked and file=='core/net.c':
  start=s.index('error_t '+fn+'(');end=s.index('uint32_t netGetRand(',start);part=s[start:end];mark='   for(i = 0, j = 0; i < NET_RAND_SEED_SIZE; i++)';assert mark in part;part=part.replace(mark,'   '+loop+mark.lstrip())
  if args.scope=='invalid':part=part.replace('   //Get exclusive access',r'   /*@ assert scope_invalid: \false; */'+'\n   //Get exclusive access',1)
  s=s[:start]+part+s[end:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for header in redirects:s=s.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 (view/file).write_text(s)
(view/'profile.h').write_text(''.join('#include "'+str(view/header)+'"\n' for header in ['core/net.h','core/net_misc.h']))
for file in ['net.c','net_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/'+file;old=subprocess.check_output(a);a[-1]=str(view/'core'/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''NetContext context;NetInterface iface;uint8_t seed[NET_RAND_SEED_SIZE];error_t result;
 size_t length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 result=netSeedRand(NULL,seed+NET_RAND_SEED_SIZE,length);
 /*@ assert null_context: result==ERROR_INVALID_PARAMETER; */
 result=netSeedRand(&context+1,NULL,length);
 /*@ assert null_seed: result==ERROR_INVALID_PARAMETER; */
 result=netSeedRand(&context,seed,0);
 /*@ assert zero_length: result==ERROR_INVALID_PARAMETER; */
 /*@ assert early_counter_unwritten: !\initialized(&context.randState.counter); */
 /*@ assert early_seed_unwritten: !\initialized(seed+(0 .. NET_RAND_SEED_SIZE-1)); */
'''
if args.scope!='invalid':
 body+=r'''context.interfaces=&iface;context.running=Frama_C_interval(INT32_MIN,INT32_MAX);context.randState.counter=(uint16_t)Frama_C_interval(0,UINT16_MAX);uint16_t old_counter=context.randState.counter;
'''
 for j in range(16):body+='seed['+str(j)+']=(uint8_t)Frama_C_interval(0,UINT8_MAX);\n'
 for j in range(8):body+='iface.eui64.b['+str(j)+']=(uint8_t)Frama_C_interval(0,UINT8_MAX);\n'
 body+=r'''result=netSeedRand(&context,seed,length);
 /*@ assert classified: result==(length>0?NO_ERROR:ERROR_INVALID_PARAMETER); */
 /*@ assert increment: length>0 ==> context.randState.counter==(old_counter+1)%65536; */
 /*@ assert state_initialized: length>0 ==> \initialized(context.randState.s+(0 .. 35)); */
 /*@ assert seed_initialized: length>0 ==> \initialized(context.randSeed+(0 .. NET_RAND_SEED_SIZE-1)); */
 /*@ assert entropy_unwritten: !\initialized(&context.entropy); */
 /*@ assert count_unwritten: !\initialized(&context.numInterfaces); */
'''
body+=r'/*@ assert deliberately_false: \false; */'
entry.write_text('#include "'+str(view/'core/net.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(NET_RAND_SEED_SIZE==16 && sizeof(Eui64)==8,"Reviewed sixteen-byte destination and identifier extent");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'core/net.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];chain=[fn,'netInitRand','netGenerateRandBit','netLock','netUnlock','osAcquireMutex','osReleaseMutex']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(chain)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a.insert(a.index('-then'),str(view/'core/net_misc.c'));ev.insert(ev.index('-main'),str(view/'core/net_misc.c'))
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set((init/'view').rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  helpers=list(a)
  for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]='netLock,netUnlock,osAcquireMutex,osReleaseMutex'
  helpers[helpers.index('-wp-report-json')+1]=str(w/'locks/report.json');helpers[helpers.index('-wp-session')+1]=str(w/'locks/session');jobs.append(('locks',helpers))
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=','.join(([fn] if args.scope=='invalid' else chain)+['proofEvaGeneratedEntry']);c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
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
