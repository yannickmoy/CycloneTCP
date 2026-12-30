"""Investigate empty/single-item SYN queues with IPv4 comparisons and checked IPv6 exclusion."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','single','empty'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpIsDuplicateSyn';view=w/'view';view.mkdir()
q='socket->synQueue';has='('+q+r'!=\null)';v4='('+has+' && '+q+'->srcAddr.length==sizeof(Ipv4Addr) && '+q+'->destAddr.length==sizeof(Ipv4Addr))';v6='('+has+' && '+q+'->srcAddr.length==sizeof(Ipv6Addr) && '+q+'->destAddr.length==sizeof(Ipv6Addr))';ip4='('+v4+' && pseudoHeader->length==sizeof(Ipv4PseudoHeader))';srcmatch='('+ip4+' && '+q+'->srcAddr.ipv4Addr==pseudoHeader->ipv4Data.srcAddr)';dstmatch='('+srcmatch+' && '+q+'->destAddr.ipv4Addr==pseudoHeader->ipv4Data.destAddr)';match='('+dstmatch+' && '+q+'->srcPort==segment->srcPort)'
fields=[('socket->synQueue',None),(q+'->next',has),(q+'->srcAddr.length',has),(q+'->destAddr.length','('+has+' && ('+q+'->srcAddr.length==sizeof(Ipv4Addr) || '+q+'->srcAddr.length==sizeof(Ipv6Addr)))'),('pseudoHeader->length','('+v4+' || '+v6+')'),(q+'->srcAddr.ipv4Addr',ip4),('pseudoHeader->ipv4Data.srcAddr',ip4),(q+'->destAddr.ipv4Addr',srcmatch),('pseudoHeader->ipv4Data.destAddr',srcmatch),(q+'->srcPort',dstmatch),('segment->srcPort',dstmatch)]
lines=[]
for field,guard in fields:
 prefix=' requires '+(guard+' ==> ' if guard else '');lines+=[prefix+'\\valid_read(&'+field+');',prefix+'\\initialized(&'+field+');']
lines += [' requires '+q+r'==\null || \object_pointer('+q+');',' requires '+has+' ==> '+q+r'->next==\null;',' requires '+v6+' ==> pseudoHeader->length!=sizeof(Ipv6PseudoHeader);',r' terminates \true;',r' exits \false;']
reads=[field for field,_ in fields];lines+=[' assigns \\result \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:socket','indirect:pseudoHeader','indirect:segment'])+';',' ensures \\result==(\\old('+match+')?TRUE:FALSE);'];spec='/*@\n'+'\n'.join(lines)+'\n*/'
if args.scope=='empty':spec=r"""/*@
 requires \valid_read(&socket->synQueue);
 requires \initialized(&socket->synQueue);
 requires socket->synQueue==\null;
 terminates \true;
 exits \false;
 assigns \result \from indirect:socket,indirect:socket->synQueue;
 ensures \result==FALSE;
*/"""
for file in ['tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=old
 if args.scope!='baseline':
  i=s.index('bool_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
  if file.endswith('.c') and args.scope=='single':
   i=s.index('bool_t '+fn+'(');k=s.index('   while(queueItem != NULL)',i);ann='   /*@\n      loop invariant head: queueItem=='+q+r' || queueItem==\null;'+'\n      loop invariant pending: queueItem!=\\null ==> flag==FALSE;\n      loop invariant finished: queueItem==\\null ==> flag==('+match+'?TRUE:FALSE);\n      loop assigns queueItem,flag;\n      loop variant queueItem==\\null?0:1;\n   */\n';s=s[:k]+ann+s[k:];k=s.index('         if(ipv6CompAddr(',i);s=s[:k]+r'         /*@ assert scope_no_ipv6_compare: \false; */'+'\n'+s[k:]
  if file.endswith('.c') and args.scope=='empty':
   i=s.index('bool_t '+fn+'(');k=s.index('   while(queueItem != NULL)',i);ann=r'   /*@ loop invariant queueItem==\null; loop invariant flag==FALSE; loop assigns queueItem,flag; loop variant 0; */'+'\n';s=s[:k]+ann+s[k:];k=s.index('{',s.index('   while(queueItem != NULL)',i))+1;s=s[:k]+'\n'+r'      /*@ assert scope_empty_queue: \false; */'+s[k:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r"""Socket empty;empty.synQueue=NULL;bool_t flag=tcpIsDuplicateSyn(&empty,NULL,NULL);
 /*@ assert empty_false: flag==FALSE; */
 Socket socket;TcpSynQueueItem item;socket.synQueue=&item;item.next=NULL;item.srcAddr.length=0;
 flag=tcpIsDuplicateSyn(&socket,NULL,NULL);
 /*@ assert unsupported_false: flag==FALSE; */
 /*@ assert unused_destination: !\initialized(&item.destAddr.length); */
 IpPseudoHeader pseudo;TcpHeader segment;item.srcAddr.length=sizeof(Ipv4Addr);item.destAddr.length=sizeof(Ipv4Addr);pseudo.length=sizeof(Ipv4PseudoHeader);
 item.srcAddr.ipv4Addr=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);item.destAddr.ipv4Addr=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);pseudo.ipv4Data.srcAddr=item.srcAddr.ipv4Addr;pseudo.ipv4Data.destAddr=item.destAddr.ipv4Addr;item.srcPort=(uint16_t)Frama_C_interval(0,UINT16_MAX);segment.srcPort=item.srcPort;
 flag=tcpIsDuplicateSyn(&socket,&pseudo,&segment);
 /*@ assert matched: flag==TRUE; */
 item.srcPort=UINT16_MAX;segment.srcPort=0;flag=tcpIsDuplicateSyn(&socket,&pseudo,&segment);
 /*@ assert wrong_port: flag==FALSE; */
 TcpSynQueueItem six;six.next=NULL;six.srcAddr.length=sizeof(Ipv6Addr);six.destAddr.length=sizeof(Ipv6Addr);pseudo.length=0;socket.synQueue=&six;
 flag=tcpIsDuplicateSyn(&socket,&pseudo,NULL);
 /*@ assert wrong_v6_length: flag==FALSE; */
 /*@ assert unused_v6_port: !\initialized(&six.srcPort); */
 /*@ assert deliberately_false: \false; */
"""
if args.scope=='empty':body=r"""Socket empty;empty.synQueue=NULL;bool_t flag=tcpIsDuplicateSyn(&empty,NULL,NULL);
 /*@ assert empty_false: flag==FALSE; */
 /*@ assert deliberately_false: \false; */
"""
entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='qed' if args.scope=='baseline' else 'alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope!='baseline':
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode=='eva' and (w/'eva/properties.csv').exists():
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'independent/report.json').exists():
  g=json.load((w/'independent/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'independent/command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'independent/result.json',{'goals':g,'accepted_general':False});print(args.scope,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 if (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/'combined/result.json',{'goals':g,'checks':rs});print('Combined',sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
