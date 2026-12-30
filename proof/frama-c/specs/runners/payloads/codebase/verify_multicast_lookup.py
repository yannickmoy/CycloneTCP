"""Check active multicast group/source lookup bounds, termination and memory effects."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','general'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);target=run/'core__net.c/netSetMacAddr';profile=target.parent;fns=['socketFindMulticastGroupEntry','socketFindMulticastSrcAddr'];checked=args.scope=='general'
specs={}
for fn in fns:
 source=fn.endswith('SrcAddr');count='group->numSources' if source else 'SOCKET_MAX_MULTICAST_GROUPS';query='srcAddr' if source else 'groupAddr';arr='group->sources' if source else 'socket->multicastGroups';addr=arr+'[j]'+('' if source else '.addr');q=query+'->';guard=count+'>0';lines=[]
 if source:lines=[r' requires \valid_read(&group->numSources);',r' requires \initialized(&group->numSources);',' requires group->numSources<=SOCKET_MAX_MULTICAST_SOURCES;',' requires group->numSources<=INT32_MAX;']
 lines+=[' requires '+guard+r' ==> \valid_read('+arr+'+(0 .. '+count+'-1));',' requires '+guard+r' ==> \valid_read('+query+');',' requires '+guard+r' ==> \initialized(&'+q+'length);',r' requires \forall integer j;0<=j<'+count+r' ==> \initialized(&'+addr+'.length);']
 for width,field in [(4,'ipv4Addr'),(16,'ipv6Addr.b')]:
  premise=r' requires \forall integer j;0<=j<'+count+' && '+addr+'.length=='+str(width)+' && '+q+'length=='+str(width)+' ==> '
  if width==4:post=r'\initialized(&'+addr+'.'+field+r') && \initialized(&'+q+field+');'
  else:post=r'\initialized('+addr+'.'+field+r'+(0 .. 15)) && \initialized('+q+field+'+(0 .. 15));'
  lines.append(premise+post)
 lines+=[r' terminates \true;',r' exits \false;']
 region=arr+'[0 .. '+count+'-1]'+('' if source else '.addr');reads=[region,query+'[0 .. ('+guard+'?0:-1)]']
 if source:reads=['group->numSources']+reads
 lines+=[' assigns \\result \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:'+query,'indirect:'+('group' if source else 'socket')]+([] if source else ['socket']))+';']
 if source:lines+=[' ensures -1<=\\result<group->numSources;']
 else:lines+=[r' ensures \result==\null || (\exists integer j;0<=j<SOCKET_MAX_MULTICAST_GROUPS && \result==&socket->multicastGroups[j]);']
 specs[fn]='/*@\n'+'\n'.join(lines)+'\n*/\n'
files=['core/socket_misc.c','core/socket_misc.h','core/net.h','core/ip.c','core/ip.h','core/socket.h','dhcp/dhcp_client.h'];redirects=['core/net.h','core/ip.h','core/socket.h','core/socket_misc.h','dhcp/dhcp_client.h']
for file in files:
 old=(r/file).read_text();s=old
 if checked and file in ['core/socket_misc.c','core/socket_misc.h']:
  for fn in fns:
   signature=('int_t ' if fn.endswith('SrcAddr') else 'SocketMulticastGroup *')+fn+'(';i=s.index(signature)
   if file.endswith('.h'):
    start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+specs[fn]+s[i:]
   else:s=s[:i]+specs[fn]+s[i:]
 if checked and file=='core/socket_misc.c':
  start=s.index('SocketMulticastGroup *socketFindMulticastGroupEntry(');end=s.index('void socketDeleteMulticastGroupEntry(',start);part=s[start:end];oldloop='/*@ loop assigns i, group;\n       loop variant SOCKET_MAX_MULTICAST_GROUPS - i; */';newloop=r'''/*@ loop invariant 0<=i<=SOCKET_MAX_MULTICAST_GROUPS;
       loop invariant group==\null;
       loop invariant \initialized(&i) && \initialized(&group);
       loop assigns i,group;
       loop variant SOCKET_MAX_MULTICAST_GROUPS-i; */''';assert oldloop in part;part=part.replace(oldloop,newloop);s=s[:start]+part+s[end:]
  start=s.index('int_t socketFindMulticastSrcAddr(');part=s[start:];oldloop='/*@ loop invariant 0 <= i <= group->numSources;\n       loop assigns i, index;\n       loop variant group->numSources - i; */';newloop=r'''/*@ loop invariant 0<=i<=group->numSources;
       loop invariant index==-1;
       loop invariant \initialized(&i) && \initialized(&index);
       loop assigns i,index;
       loop variant group->numSources-i; */''';assert oldloop in part;s=s[:start]+part.replace(oldloop,newloop)
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for header in redirects:s=s.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 dest=view/file;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
(view/'profile.h').write_text(''.join('#include "'+str(view/header)+'"\n' for header in ['core/net.h','core/ip.h','core/socket_misc.h']))
for file in ['socket_misc.c','ip.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P','-DSOCKET_MAX_MULTICAST_GROUPS=4'];a[-1]='core/'+file;old=subprocess.check_output(a);a[-1]=str(view/'core'/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''Socket socket;SocketMulticastGroup group;IpAddr query;int_t found;SocketMulticastGroup *match;
 group.numSources=0;found=socketFindMulticastSrcAddr(&group,NULL);
 /*@ assert empty_source: found==-1; */
 /*@ assert count_only: !\initialized(&group.filterMode); */
'''
for name in ['query']+['group.sources['+str(i)+']' for i in range(4)]+['socket.multicastGroups['+str(i)+'].addr' for i in range(4)]:
 body+=name+'.length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);\n'
 body+='if('+name+'.length==4){'+name+'.ipv4Addr=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);}\n'
 body+='if('+name+'.length==16){'+''.join(name+'.ipv6Addr.b['+str(j)+']=(uint8_t)Frama_C_interval(0,UINT8_MAX);' for j in range(16))+'}\n'
body+=r'''group.numSources=(uint_t)Frama_C_interval(0,4);
 found=socketFindMulticastSrcAddr(&group,&query);
 /*@ assert index_range: -1<=found<group.numSources; */
 /*@ assert mode_unwritten: !\initialized(&group.filterMode); */
 match=socketFindMulticastGroupEntry(&socket,&query);
 /*@ assert member: match==\null || match==&socket.multicastGroups[0] || match==&socket.multicastGroups[1] || match==&socket.multicastGroups[2] || match==&socket.multicastGroups[3]; */
 /*@ assert type_unwritten: !\initialized(&socket.type); */
 /*@ assert deliberately_false: \false; */
'''
entry.write_text('#include "'+str(view/'core/socket_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(SOCKET_MAX_MULTICAST_GROUPS==4 && SOCKET_MAX_MULTICAST_SOURCES==4 && IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED,"Four active dual-stack group/source slots");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'core/socket_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(fns)
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY,IP_ADDR_ANY,IP_ADDR_UNSPECIFIED']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];chain=fns+['ipCompAddr']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(chain)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
for file in [str(view/'core/ip.c')]:a.insert(a.index('-then'),file);ev.insert(ev.index('-main'),file)
a=[x+' -DSOCKET_MAX_MULTICAST_GROUPS=4 -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -DSOCKET_MAX_MULTICAST_GROUPS=4 -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  helpers=list(a)
  for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]='ipCompAddr'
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
