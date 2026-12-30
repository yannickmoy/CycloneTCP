"""Verify FTP passive-port selection and ordinary arithmetic/state effects with actual helper bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','general','sequential'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'ftp__ftp_server_commands.c/ftpServerProcessNoop';profile=target.parent;fn='ftpServerGetPassivePort';view=w/'view';view.mkdir()
invalid='(context->passivePort<context->passivePortMin || context->passivePort>context->passivePortMax)'
generated='('+invalid+' && context->passivePortMax>context->passivePortMin)'
lines=[]
for field in ['passivePort','passivePortMin','passivePortMax']:
 lines+=[' requires \\valid_read(&context->'+field+');',' requires \\initialized(&context->'+field+');']
lines+=[' requires \\valid(&context->passivePort);']
if args.scope=='sequential':lines+=[' requires !'+invalid+';']
else:
 for field in ['context->netContext','context->netContext->running']:
  lines+=[' requires '+invalid+' ==> \\valid_read(&'+field+');',' requires '+invalid+' ==> \\initialized(&'+field+');']
 lines+=[' requires '+invalid+' && context->netContext->running!=0 ==> \\object_pointer(&context->netContext->mutex);']
 lines+=[' requires '+generated+' ==> \\valid(context->netContext->randState.s+(0 .. 35));',' requires '+generated+' ==> \\initialized(context->netContext->randState.s+(0 .. 35));',' requires '+generated+' ==> \\valid_read(&context->netContext->entropy);',' requires '+generated+' ==> \\initialized(&context->netContext->entropy);']
lines+=[' terminates \\true;',' exits \\false;']
def region(field,guard):return '(&'+field+')[0 .. (\\at('+guard+',Pre) ? 0 : -1)]'
reads=['context->'+f for f in ['passivePort','passivePortMin','passivePortMax']]
if args.scope!='sequential':reads+=[region('context->netContext',invalid),region('context->netContext->running',invalid),region('context->netContext->entropy',generated),'\\at(context->netContext,Pre)->randState.s[0 .. (\\at('+generated+',Pre) ? 35 : -1)]']
deps=','.join(reads+['indirect:'+x for x in reads]+['indirect:context'])
lines+=[' assigns context->passivePort,\\result \\from '+deps+';']
if args.scope!='sequential':lines+=[' assigns \\at(context->netContext,Pre)->randState.s[0 .. (\\at('+generated+',Pre) ? 35 : -1)] \\from '+deps+';']
lines+=[' ensures \\initialized(&context->passivePort);',' ensures !\\old('+invalid+') ==> \\result==\\old(context->passivePort);',' ensures !\\old('+invalid+') ==> context->passivePort==(\\old(context->passivePort)<\\old(context->passivePortMax) ? \\old(context->passivePort)+1 : \\old(context->passivePortMin));']
if args.scope!='sequential':lines+=[' ensures \\old('+invalid+') && \\old(context->passivePortMax)<=\\old(context->passivePortMin) ==> \\result==\\old(context->passivePortMin);',' ensures \\old('+invalid+') && \\old(context->passivePortMax)<=\\old(context->passivePortMin) ==> context->passivePort==\\old(context->passivePortMin);',' ensures \\old('+generated+') ==> \\old(context->passivePortMin)<=\\result<=\\old(context->passivePortMax);',' ensures \\old('+generated+') ==> \\initialized(\\old(context->netContext)->randState.s+(0 .. 35));']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
def strip_contract(s,signature):
 i=s.index(signature);start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert s[end:i].strip() in ['', '#endif']
 if s[end:i].strip()=='#endif':
  guard=s.rfind('#if',0,start);assert s[guard:start].strip()=='#if defined(_OS_PORT_NONE_H)';start=guard;end=i
 out=s[:start]+s[end:];assert v.verify.tokens(s)==v.verify.tokens(out);return out
for name in ['ftp/ftp_server_misc.c','ftp/ftp_server_misc.h','core/net.c','core/net.h','core/net_misc.c','core/net_misc.h']:
 original=(r/name).read_text();s=original
 if name.startswith('ftp/') and args.scope!='baseline':
  i=s.index('uint16_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 if name=='ftp/ftp_server_misc.c' and args.scope=='sequential':
  mark='      //Generate a random port number\n';i=s.index(mark,s.index('uint16_t '+fn+'('));s=s[:i]+'      /*@ assert scope_sequential: \\false; */\n'+s[i:]
 if name in ['core/net.c','core/net.h']:
  for signature in ['uint32_t netGetRandRange(','void netLock(','void netUnlock(']:s=strip_contract(s,signature)
 if name in ['core/net_misc.c','core/net_misc.h']:
  for signature in ['uint32_t netGenerateRandRange(','uint32_t netGenerateRand(']:s=strip_contract(s,signature)
 if name in ['core/net_misc.c','core/net_misc.h']:
  i=s.index('uint32_t netGenerateRandBit(');start=s.rfind('/*@',0,i);end=s.index('*/',start);s=s[:end]+r'   ensures \forall uint16_t *q; \initialized{Pre}(q) ==> \initialized(q);'+'\n'+s[end:]
 if name=='core/net_misc.c':
  for frame in ['loop assigns i, value, context->randState.s[0 .. 35];','loop assigns i, state->s[1 .. 35];']:
   assert s.count(frame)==1
   s=s.replace(frame,r'loop invariant \forall uint16_t *q; \initialized{Pre}(q) ==> \initialized(q);'+'\n      '+frame)
 assert v.verify.tokens(original)==v.verify.tokens(s)
 for header in ['core/net.h','core/net_misc.h','ftp/ftp_server_misc.h']:s=s.replace('#include "'+header+'"','#include "'+str(view/pathlib.Path(header).name)+'"')
 (view/pathlib.Path(name).name).write_text(s)
common=r/'proof/frama-c/models/common_helpers.h';s=common.read_text()
for signature in ['void osAcquireMutex(','void osReleaseMutex(']:s=strip_contract(s,signature)
commonview=view/'common_helpers.h';commonview.write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='ftp/ftp_server_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'ftp_server_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;assert any(x['name']==fn for x in inventory.definitions(new.decode()));v.write_json(w/'native.json',{'preprocessing_identical':True,'enabled_body_present':True,'sha256':hashlib.sha256(new).hexdigest()});a=list(native);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,cwd=r).decode();(w/'native-macros.txt').write_text(macros);assert '#define FTP_SERVER_SUPPORT ENABLED' in macros and '#define FTP_SERVER_TLS_SUPPORT ENABLED' in macros
entry=w/'entry.c';body=r'''FtpServerContext c;uint16_t result;
 c.passivePortMin=10;c.passivePortMax=12;c.passivePort=11;
 result=ftpServerGetPassivePort(&c);
 /*@ assert increment: result==11 && c.passivePort==12 && !\initialized(&c.netContext); */
 result=ftpServerGetPassivePort(&c);
 /*@ assert wrap: result==12 && c.passivePort==10 && !\initialized(&c.netContext); */
 c.passivePortMin=UINT16_MAX;c.passivePortMax=UINT16_MAX;c.passivePort=UINT16_MAX;
 result=ftpServerGetPassivePort(&c);
 /*@ assert largest: result==UINT16_MAX && c.passivePort==UINT16_MAX; */
 c.passivePortMin=(uint16_t)Frama_C_interval(0,UINT16_MAX);c.passivePortMax=(uint16_t)Frama_C_interval(0,UINT16_MAX);c.passivePort=(uint16_t)Frama_C_interval(0,UINT16_MAX);
 uint16_t oldport=c.passivePort,lo=c.passivePortMin,hi=c.passivePortMax;
 if(lo<=oldport && oldport<=hi){result=ftpServerGetPassivePort(&c);/*@ assert sequential: result==oldport && c.passivePort==(oldport<hi?oldport+1:lo); */}
'''
if args.scope!='sequential':body+=r'''NetContext ctx;ctx.running=0;c.netContext=&ctx;
 c.passivePortMin=5;c.passivePortMax=5;c.passivePort=0;
 result=ftpServerGetPassivePort(&c);
 /*@ assert equal_bounds: result==5 && c.passivePort==5 && !\initialized(&ctx.entropy); */
 c.passivePortMin=12;c.passivePortMax=10;c.passivePort=0;
 result=ftpServerGetPassivePort(&c);
 /*@ assert inverted: result==12 && c.passivePort==12 && !\initialized(&ctx.entropy); */
 ctx.running=Frama_C_interval(INT32_MIN,INT32_MAX);ctx.entropy=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 for(unsigned i=0;i<36;i++)ctx.randState.s[i]=(uint8_t)Frama_C_interval(0,UINT8_MAX);
 c.passivePortMin=100;c.passivePortMax=200;c.passivePort=0;
 result=ftpServerGetPassivePort(&c);
 /*@ assert generated: 100<=result<=200 && 100<=c.passivePort<=200; */
'''
if args.scope!='sequential':
 body=body.replace(' c.passivePortMin=(uint16_t)Frama_C_interval', ' NetContext general_ctx;general_ctx.running=0;general_ctx.entropy=0;for(unsigned i=0;i<36;i++)general_ctx.randState.s[i]=0;c.netContext=&general_ctx;\n c.passivePortMin=(uint16_t)Frama_C_interval')
body='unsigned i;\n'+body
for obj in ['ctx','general_ctx']:
 old='for(unsigned i=0;i<36;i++)'+obj+'.randState.s[i]='
 annotation='/*@ loop invariant 0<=i<=36; loop invariant \\initialized('+obj+'.randState.s+(0 .. i-1)); loop assigns i,'+obj+'.randState.s[0 .. 35]'+(',Frama_C_entropy_source' if obj=='ctx' else '')+'; loop variant 36-i; */\n'
 body=body.replace(old,annotation+'for(i=0;i<36;i++)'+obj+'.randState.s[i]=')
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'ftp_server_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('ftp/ftp_server_commands.c')]=str(view/'ftp_server_misc.c');a=[x+' -include '+str(commonview) if x.startswith('-cpp-extra-args=') else x for x in a];a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a[a.index('-then'):a.index('-then')]=[str(view/'net.c'),str(view/'net_misc.c'),str(r.parent/'Common/os_port_none.c'),str(b/'strategies/net_random_shift.c'),'-inline-calls','netGetRandRange,netGenerateRandRange,netGenerateRand,netLock,netUnlock,osAcquireMutex,osReleaseMutex']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-script')+1]='init';a[a.index('-wp-init-const')]='-wp-no-init-const';a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];
if args.scope=='baseline':a[a.index('-wp-timeout')+1]='1'
a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-no-filter-init']
eva_src=target/'eva/ftpServerProcessNoop/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x+' -include '+str(commonview) if x.startswith('-cpp-extra-args=') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'net.c'),str(view/'net_misc.c'),str(r.parent/'Common/os_port_none.c'),str(b/'strategies/net_random_shift.c'),'-inline-calls','netGetRandRange,netGenerateRandRange,netGenerateRand,netLock,netUnlock,osAcquireMutex,osReleaseMutex']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality,octagon','-eva-equality-through-calls','all','-eva-octagon-through-calls'];extra={src,eva_src,entry,pathlib.Path(__file__),common,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));strategy=w/'strategy.c';strategy.write_text('/*@ \\wp::strategy FtpPortHelper: SMT, \\tactic("Wp.split", \\incontext(p: ((x == 0) || (x == 1))), \\select(p), \\children(SMT)); */\n');extra.add(strategy);before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope!='baseline':
  helper=list(a);helper.insert(helper.index('-then'),str(strategy));helper+=['-wp-strategy','FtpPortHelper'];helper[helper.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5'
  for flag in ['-wp-fct','-rte-initialized']:helper[helper.index(flag)+1]='netGenerateRandBit'
  helper[helper.index('-wp-report-json')+1]=str(w/'helper/report.json');helper[helper.index('-wp-session')+1]=str(w/'helper/session');
  if args.scope!='sequential':jobs.append(('helper',helper))
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'netGenerateRandBit','proofEvaGeneratedEntry']];v.write_json(w/mode/'result.json',{'checks':rs});print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
