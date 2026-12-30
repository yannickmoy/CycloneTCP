"""Check UDP ephemeral-port bounds, termination and memory effects with actual helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--implementation',choices=['modular','inlined'],default='modular');p.add_argument('--context',choices=['mixed','initialized','empty'],default='mixed');p.add_argument('--scope',choices=['baseline','bounds'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='udpGetDynamicPort';checked=args.scope=='bounds'
spec=r'''/*@
 requires \valid(context);
 requires \initialized(context->randState.s+(0 .. 35));
 requires \initialized(&context->entropy);
 requires \forall integer j; 0<=j<SOCKET_MAX_COUNT ==> \initialized(&context->socketTable[j].type);
 requires \forall integer j; 0<=j<SOCKET_MAX_COUNT && context->socketTable[j].type==SOCKET_TYPE_DGRAM ==> \initialized(&context->socketTable[j].localPort);
 requires \forall integer j;0<=j<UDP_CALLBACK_TABLE_SIZE ==> \initialized(&context->udpCallbackTable[j].callback);
 requires \forall integer j;0<=j<UDP_CALLBACK_TABLE_SIZE && context->udpCallbackTable[j].callback!=\null ==> \initialized(&context->udpCallbackTable[j].port);
 terminates \true;
 exits \false;
 assigns context->randState.s[0 .. 35] \from context->randState.s[0 .. 35],context->entropy,indirect:context;
 assigns \result \from context->randState.s[0 .. 35],context->entropy,
   context->socketTable[0 .. SOCKET_MAX_COUNT-1].type,
   context->socketTable[0 .. SOCKET_MAX_COUNT-1].localPort,
   context->udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].callback,context->udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].port,
   indirect:context->udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].callback,indirect:context->udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].port,
   indirect:context->randState.s[0 .. 35],indirect:context->entropy,indirect:context,indirect:context->socketTable[0 .. SOCKET_MAX_COUNT-1].type,
   indirect:context->socketTable[0 .. SOCKET_MAX_COUNT-1].localPort;
 ensures SOCKET_EPHEMERAL_PORT_MIN<=\result<=SOCKET_EPHEMERAL_PORT_MAX;
 ensures \initialized(context->randState.s+(0 .. 35));
*/'''
loop=r'''/*@
 loop invariant 0<=i<=n;
 loop invariant n==SOCKET_EPHEMERAL_PORT_MAX-SOCKET_EPHEMERAL_PORT_MIN+1;
 loop invariant SOCKET_EPHEMERAL_PORT_MIN<=port<=SOCKET_EPHEMERAL_PORT_MAX;
 loop invariant \initialized(&i) && \initialized(&n) && \initialized(&port);
 loop assigns i,port;
 loop variant n-i;
 */
   '''
files=['core/udp.c','core/udp.h','core/net.h','core/net_misc.c','core/net_misc.h','core/socket.h','dhcp/dhcp_client.h'];redirects=['core/net.h','core/net_misc.h','core/udp.h','core/socket.h','dhcp/dhcp_client.h']
for file in files:
 old=(r/file).read_text();s=old
 if checked and file in ['core/udp.c','core/udp.h']:
  i=s.index('uint16_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+(spec+'\n' if file.endswith('.c') else '')+s[i:]
 if checked and file=='core/udp.c':
  mark='   for(i = 0; i < n && udpIsPortInUse(context, port); i++)';assert s.count(mark)==1;s=s.replace(mark,'   '+loop+mark.lstrip())
  i=s.index('bool_t udpIsPortInUse(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;contract=s[start:end];contract=contract.replace(r'   assigns \nothing;',r'   terminates \true;'+'\n'+r'   exits \false;'+'\n'+r'   assigns \nothing;');s=s[:start]+contract+s[end:]
 if args.implementation=='inlined' and file in ['core/net_misc.c','core/net_misc.h']:
  for signature in ['uint32_t netGenerateRandRange(','uint32_t netGenerateRand(']:
   i=s.index(signature);start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+s[end:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for header in redirects:s=s.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 dest=view/file;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
(view/'profile.h').write_text(''.join('#include "'+str(view/header)+'"\n' for header in ['core/net.h','core/net_misc.h','core/udp.h']))
for file in ['udp.c','net_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/'+file;old=subprocess.check_output(a);a[-1]=str(view/'core'/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''NetContext context;unsigned i;uint16_t result;
 context.entropy=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 /*@ loop invariant 0<=i<=36; loop invariant \initialized(context.randState.s+(0 .. i-1)); loop assigns i,context.randState.s[0 .. 35],Frama_C_entropy_source; loop variant 36-i; */
 for(i=0;i<36;i++)context.randState.s[i]=(uint8_t)Frama_C_interval(0,UINT8_MAX);
 /*@ loop invariant 0<=i<=SOCKET_MAX_COUNT;
 loop invariant \forall integer j;0<=j<i ==> \initialized(&context.socketTable[j].type);
 loop invariant \forall integer j;0<=j<i && context.socketTable[j].type==SOCKET_TYPE_DGRAM ==> \initialized(&context.socketTable[j].localPort);
 loop assigns i,context.socketTable[0 .. SOCKET_MAX_COUNT-1].type,context.socketTable[0 .. SOCKET_MAX_COUNT-1].localPort,Frama_C_entropy_source; loop variant SOCKET_MAX_COUNT-i; */
 for(i=0;i<SOCKET_MAX_COUNT;i++){
  context.socketTable[i].type=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
  if(context.socketTable[i].type==SOCKET_TYPE_DGRAM)context.socketTable[i].localPort=(uint16_t)Frama_C_interval(0,UINT16_MAX);
 }
 /*@ loop invariant 0<=i<=UDP_CALLBACK_TABLE_SIZE;
 loop invariant \forall integer j;0<=j<i ==> \initialized(&context.udpCallbackTable[j].callback);
 loop invariant \forall integer j;0<=j<i ==> \initialized(&context.udpCallbackTable[j].port);
 loop assigns i,context.udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].callback,context.udpCallbackTable[0 .. UDP_CALLBACK_TABLE_SIZE-1].port,Frama_C_entropy_source; loop variant UDP_CALLBACK_TABLE_SIZE-i; */
 for(i=0;i<UDP_CALLBACK_TABLE_SIZE;i++){
 context.udpCallbackTable[i].callback=Frama_C_interval(0,1)?portCallback:NULL;
 context.udpCallbackTable[i].port=(uint16_t)Frama_C_interval(0,UINT16_MAX);
 }
 result=udpGetDynamicPort(&context);
 /*@ assert bounds: SOCKET_EPHEMERAL_PORT_MIN<=result<=SOCKET_EPHEMERAL_PORT_MAX; */
 /*@ assert state_initialized: \initialized(context.randState.s+(0 .. 35)); */
 /*@ assert running_unwritten: !\initialized(&context.running); */
 /*@ assert deliberately_false: \false; */
'''
if args.context=='initialized':
 body=body.replace('0<=j<i && context.socketTable[j].type==SOCKET_TYPE_DGRAM ==>','0<=j<i ==>')
 body=body.replace('if(context.socketTable[i].type==SOCKET_TYPE_DGRAM)context.socketTable[i].localPort','context.socketTable[i].localPort')
if args.context=='empty':
 body=body.replace('context.socketTable[i].type=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);','context.socketTable[i].type=SOCKET_TYPE_UNUSED;')
 body=body.replace('loop invariant \\forall integer j;0<=j<i ==> \\initialized(&context.socketTable[j].type);','loop invariant \\forall integer j;0<=j<i ==> \\initialized(&context.socketTable[j].type) && context.socketTable[j].type==SOCKET_TYPE_UNUSED;')
callback='static void portCallback(NetInterface *interface,const IpPseudoHeader *pseudoHeader,const UdpHeader *header,const NetBuffer *buffer,size_t offset,const NetRxAncillary *ancillary,void *param) {}\n'
entry.write_text('#include "'+str(view/'core/udp.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(UDP_SUPPORT==ENABLED,"UDP enabled");\n'+callback+'void proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'core/udp.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5' if checked else 'qed';a[a.index('-wp-strategy')+1]='RandShiftCases';a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];chain=[fn,'udpIsPortInUse','netGenerateRandRange','netGenerateRand','netGenerateRandBit']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(chain)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
for file in [str(view/'core/net_misc.c'),str(b/'strategies/net_random_shift.c')]:a.insert(a.index('-then'),file);ev.insert(ev.index('-main'),file)
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
if args.implementation=='inlined':
 a[a.index('-then'):a.index('-then')]=['-inline-calls','netGenerateRandRange,netGenerateRand'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','netGenerateRandRange,netGenerateRand'];chain=[fn,'udpIsPortInUse','netGenerateRandBit']
helper_strategy=w/'helper-strategy.c';helper_strategy.write_text(r'/*@ \wp::strategy PortBit: SMT, \tactic("Wp.split", \incontext(p: ((x == 0) || (x == 1))), \select(p), \children(SMT)); */'+'\n')
extra={helper_strategy,wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  for mode,names in [('lookup',['udpIsPortInUse']),('generator',['netGenerateRandBit'] if args.implementation=='inlined' else ['netGenerateRandRange','netGenerateRand','netGenerateRandBit'])]:
   helpers=list(a)
   if mode=='generator':helpers.insert(helpers.index('-then'),str(helper_strategy));helpers[helpers.index('-wp-strategy')+1]='PortBit'
   for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]=','.join(names)
   helpers[helpers.index('-wp-report-json')+1]=str(w/mode/'report.json');helpers[helpers.index('-wp-session')+1]=str(w/mode/'session');jobs.append((mode,helpers))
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
