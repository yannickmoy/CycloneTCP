"""Compose silent socket registration with actual transport and lock helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__)
for flag in ['run','tcp-helper-run','datagram-helper-run','out']:p.add_argument('--'+flag,type=pathlib.Path,required=True)
p.add_argument('--context',choices=['mixed','partitioned'],default='mixed');p.add_argument('--scope',choices=['baseline','silent'],required=True);args=p.parse_args();run=args.run.resolve();tcp=args.tcp_helper_run.resolve();datagram=args.datagram_helper_run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='socketRegisterEvents';checked=args.scope=='silent'
N=r'socket!=\null';T='socket->type==SOCKET_TYPE_STREAM';D='(socket->type==SOCKET_TYPE_DGRAM || socket->type==SOCKET_TYPE_RAW_IP || socket->type==SOCKET_TYPE_RAW_ETH)';S='('+T+' || '+D+')';TX='('+T+' && (socket->state==TCP_STATE_ESTABLISHED || socket->state==TCP_STATE_CLOSE_WAIT))';RX='('+T+' && (socket->state==TCP_STATE_ESTABLISHED || socket->state==TCP_STATE_FIN_WAIT_1 || socket->state==TCP_STATE_FIN_WAIT_2))'
lines=[]
for field in ['eventMask','userEvent']:lines+=[' requires '+N+r' ==> \valid(&socket->'+field+');']
fields=[('type',None),('netContext',None),('userEvent',None),('eventMask',r'socket->userEvent!=\null'),('interface',S),('receiveQueue',D),('state',T),('sndUser',TX),('sndNxt',TX),('sndUna',TX),('txBufferSize',TX),('rcvUser',RX),('synQueue','('+T+' && socket->state==TCP_STATE_LISTEN)')]
for field,guard in fields:
 prefix=' requires '+N+(' && '+guard if guard else '')+' ==> ';lines+=[prefix+r'\valid_read(&socket->'+field+');',prefix+r'\initialized(&socket->'+field+');']
lines+=[' requires '+N+r' ==> \valid_read(socket->netContext);',' requires '+N+r' ==> (socket->userEvent==\null || \object_pointer(socket->userEvent));',' requires '+N+r' ==> (event==\null || \object_pointer(event));',' requires '+N+' && '+S+r' ==> \valid(&socket->eventFlags);',' requires '+N+' && '+S+' ==> eventMask==0;',' requires '+N+' && '+S+r' && socket->userEvent!=\null ==> socket->eventMask==0;',' requires '+N+' && '+S+r' ==> (socket->interface==\null || \object_pointer(socket->interface));',' requires '+N+' && '+S+r' && socket->interface!=\null ==> \valid_read(&socket->interface->linkState);',' requires '+N+' && '+S+r' && socket->interface!=\null ==> \initialized(&socket->interface->linkState);',' requires '+N+' && '+D+r' ==> (socket->receiveQueue==\null || \object_pointer(socket->receiveQueue));',' requires '+N+' && '+T+r' && socket->state==TCP_STATE_LISTEN ==> (socket->synQueue==\null || \object_pointer(socket->synQueue));',r' terminates \true;',r' exits \false;']
region='socket[0 .. ('+N+'?0:-1)]';signal='socket[0 .. ('+N+' && '+S+'?0:-1)]';reads=['event','eventMask']+[region+'.'+field for field,_ in fields]+['socket->interface[0 .. ('+N+' && '+S+r' && socket->interface!=\null?0:-1)].linkState']
lines+=[' assigns '+region+'.eventMask,'+region+'.userEvent,'+signal+'.eventFlags \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:socket'])+';',' ensures '+N+r' ==> socket->userEvent==event;',' ensures '+N+r' ==> \initialized(&socket->userEvent);',' ensures '+N+r' ==> socket->eventMask==(\old(socket->userEvent)!=\null?(\old(socket->eventMask)|eventMask):eventMask);',' ensures '+N+r' ==> \initialized(&socket->eventMask);',' ensures '+N+' && '+S+' ==> socket->eventFlags==0;',' ensures '+N+' && '+S+r' ==> \initialized(&socket->eventFlags);'];spec='/*@\n'+'\n'.join(lines)+'\n*/'
redirects=['core/net.h','dhcp/dhcp_client.h','core/udp.h','core/raw_socket.h','core/tcp_misc.h','core/socket_misc.h']
files=['core/socket_misc.c','core/socket_misc.h','core/net.c','core/net.h','dhcp/dhcp_client.h','core/tcp_misc.c','core/tcp_misc.h','core/udp.c','core/udp.h','core/raw_socket.c','core/raw_socket.h']
for file in files:
 old=(r/file).read_text();s=old
 if checked and file in ['core/tcp_misc.c','core/tcp_misc.h']:s=(tcp/'view'/pathlib.Path(file).name).read_text().replace(str(tcp/'view/tcp_misc.h'),'core/tcp_misc.h')
 if checked and file in ['core/udp.c','core/udp.h','core/raw_socket.c','core/raw_socket.h']:
  s=(datagram/'view'/file).read_text()
  for header in ['core/net.h','dhcp/dhcp_client.h','core/udp.h','core/raw_socket.h']:s=s.replace(str(datagram/'view'/header),header)
 if checked and file=='core/socket_misc.c':i=s.index('void '+fn+'(');s=s[:i]+spec+'\n'+s[i:]
 if checked and file=='core/socket_misc.h':
  i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for header in redirects:s=s.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 dest=view/file;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
(view/'profile.h').write_text(''.join('#include "'+str(view/header)+'"\n' for header in ['core/net.h','core/tcp_misc.h','core/udp.h','core/raw_socket.h','core/socket_misc.h']))
for file in ['socket_misc.c','net.c','tcp_misc.c','udp.c','raw_socket.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/'+file;old=subprocess.check_output(a);a[-1]=str(view/'core'/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''NetContext context;NetInterface iface;OsEvent oldEvent,newEvent;SocketQueueItem queue;TcpSynQueueItem syn;
 uint_t mask=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socketRegisterEvents(NULL,&newEvent,mask);
 iface.linkState=Frama_C_interval(INT32_MIN,INT32_MAX);
'''
for index,typ in enumerate(['SOCKET_TYPE_STREAM','SOCKET_TYPE_DGRAM','SOCKET_TYPE_RAW_IP','SOCKET_TYPE_RAW_ETH']):
 name='s'+str(index);body+='Socket '+name+';'+name+'.type='+typ+';'+name+'.netContext=&context;'+name+'.interface=&iface;'+name+'.userEvent=Frama_C_interval(0,1)?&oldEvent:NULL;if('+name+'.userEvent!=NULL)'+name+'.eventMask=0;\n'
 if index==0:
  body+=name+'.state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);'+name+'.synQueue=&syn;\n'
  for field in ['sndUser','sndNxt','sndUna','rcvUser']:body+=name+'.'+field+'=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);\n'
  body+=name+'.txBufferSize=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);\n'
 else:body+=name+'.receiveQueue=&queue;\n'
 body+='socketRegisterEvents(&'+name+',&newEvent,0);\n /*@ assert mask_'+name+': '+name+'.eventMask==0; */\n /*@ assert user_'+name+': '+name+'.userEvent==&newEvent; */\n /*@ assert flags_'+name+': '+name+'.eventFlags==0; */\n /*@ assert event_unused_'+name+r': !\initialized(&'+name+'.event); */\n'
body+=r'''Socket other;other.type=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 if(other.type!=SOCKET_TYPE_STREAM && other.type!=SOCKET_TYPE_DGRAM && other.type!=SOCKET_TYPE_RAW_IP && other.type!=SOCKET_TYPE_RAW_ETH){
 other.netContext=&context;other.userEvent=NULL;
 socketRegisterEvents(&other,&newEvent,mask);
 /*@ assert unsupported_mask: other.eventMask==mask; */
 /*@ assert unsupported_user: other.userEvent==&newEvent; */
 /*@ assert unsupported_flags: !\initialized(&other.eventFlags); */
 uint_t second=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socketRegisterEvents(&other,NULL,second);
 /*@ assert union_mask: other.eventMask==(mask|second); */
 /*@ assert null_user: other.userEvent==\null; */
 }
 /*@ assert event_unwritten: !\initialized(&newEvent); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 /*@ assert deliberately_false: \false; */
'''
if args.context=='partitioned':
 start=body.index('Socket other;');end=body.index(' /*@ assert event_unwritten:',start);part=body[start:end];inner=part[part.index(' other.netContext='):part.rfind(' }')];parts=[]
 for label,typ in [('unused','0'),('high','(uint_t)Frama_C_unsigned_long_long_interval(5,UINT32_MAX)')]:
  c=inner.replace('assert unsupported_','assert '+label+'_unsupported_').replace('assert union_mask','assert '+label+'_union_mask').replace('assert null_user','assert '+label+'_null_user')
  parts.append('{ Socket other;other.type='+typ+';\n'+c+'\n}\n')
 body=body[:start]+'\n'.join(parts)+body[end:]
 body='_Static_assert(SOCKET_TYPE_UNUSED==0 && SOCKET_TYPE_STREAM==1 && SOCKET_TYPE_DGRAM==2 && SOCKET_TYPE_RAW_IP==3 && SOCKET_TYPE_RAW_ETH==4,"Reviewed type partition");\n'+body
entry.write_text('#include "'+str(view/'core/socket_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(TCP_SUPPORT==ENABLED && UDP_SUPPORT==ENABLED && RAW_SOCKET_SUPPORT==ENABLED,"All transports enabled");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'core/socket_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];chain=[fn,'tcpUpdateEvents','udpUpdateEvents','rawSocketUpdateEvents','netLock','netUnlock','osAcquireMutex','osReleaseMutex']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(chain)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
for file in ['net.c','tcp_misc.c','udp.c','raw_socket.c']:a.insert(a.index('-then'),str(view/'core'/file));ev.insert(ev.index('-main'),str(view/'core'/file))
a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set((tcp/'view').glob('*.[ch]'))|set((datagram/'view').rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  helpers=list(a)
  for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]='netLock,netUnlock,osAcquireMutex,osReleaseMutex'
  helpers[helpers.index('-wp-report-json')+1]=str(w/'helpers/report.json');helpers[helpers.index('-wp-session')+1]=str(w/'helpers/session');jobs.append(('helpers',helpers))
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
