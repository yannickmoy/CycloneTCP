"""Investigate first-match TFTP server connection lookup with actual dual-stack comparison."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['general','non-ipv6-pair','guarded'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);(view/'tftp').mkdir();fn='tftpServerFindConnection';profile=run/'tftp__tftp_server_misc.c';target=profile/fn;count='TFTP_SERVER_MAX_CONNECTIONS';conn='context->connection[j]';eligible=conn+'.state!=TFTP_STATE_CLOSED && '+conn+'.interface==interface';need='tftpLookupNeedsAddress(context,interface)';match='tftpLookupMatches(context,interface,clientIpAddr,clientPort,j)'
pred=r"""/*@
 predicate tftpLookupNeedsAddress{L}(TftpServerContext *c,NetInterface *iface) =
  \exists integer j;0<=j<TFTP_SERVER_MAX_CONNECTIONS && c->connection[j].state!=TFTP_STATE_CLOSED && c->connection[j].interface==iface;
 predicate tftpLookupAddressEqual{L}(IpAddr *a,IpAddr *b) =
  (a->length==0 && b->length==0) || (a->length==4 && b->length==4 && a->ipv4Addr==b->ipv4Addr) ||
  (a->length==16 && b->length==16 && (\forall integer k;0<=k<16 ==> a->ipv6Addr.b[k]==b->ipv6Addr.b[k]));
 predicate tftpLookupMatches{L}(TftpServerContext *c,NetInterface *iface,IpAddr *query,uint16_t port,integer j) =
  c->connection[j].state!=TFTP_STATE_CLOSED && c->connection[j].interface==iface && tftpLookupAddressEqual(&c->connection[j].clientIpAddr,query) && c->connection[j].clientPort==port;
*/
"""
lines=[' requires \\valid_read(context->connection+(0 .. '+count+'-1));',' requires \\forall integer j;0<=j<'+count+' ==> \\initialized(&'+conn+'.state);',' requires \\forall integer j;0<=j<'+count+' && '+conn+'.state!=TFTP_STATE_CLOSED ==> \\initialized(&'+conn+'.interface);']
lines+=[' requires \\forall integer j;0<=j<'+count+' && '+conn+'.state!=TFTP_STATE_CLOSED ==> ('+conn+'.interface==\\null || \\object_pointer('+conn+'.interface));']
if args.mode=='guarded':lines+=[' requires !'+need+';']
else:
 lines+=[' requires '+need+r' ==> \valid_read(clientIpAddr);',' requires '+need+r' ==> \initialized(&clientIpAddr->length);',' requires \\forall integer j;0<=j<'+count+' && '+eligible+' ==> \\initialized(&'+conn+'.clientIpAddr.length) && \\initialized(&'+conn+'.clientPort);',' requires \\forall integer j;0<=j<'+count+' && '+eligible+' && '+conn+'.clientIpAddr.length==4 && clientIpAddr->length==4 ==> \\initialized(&'+conn+'.clientIpAddr.ipv4Addr) && \\initialized(&clientIpAddr->ipv4Addr);',' requires \\forall integer j;0<=j<'+count+' && '+eligible+' && '+conn+'.clientIpAddr.length==16 && clientIpAddr->length==16 ==> \\initialized('+conn+'.clientIpAddr.ipv6Addr.b+(0 .. 15)) && \\initialized(clientIpAddr->ipv6Addr.b+(0 .. 15));']
 if args.mode=='non-ipv6-pair':lines+=[' requires \\forall integer j;0<=j<'+count+' && '+eligible+' ==> !('+conn+'.clientIpAddr.length==16 && clientIpAddr->length==16);']
lines += [r' terminates \true;',r' exits \false;',' behavior guarded:','  assumes !'+need+';','  assigns \\result \\from indirect:context,indirect:interface,indirect:context->connection[0 .. '+count+'-1].state,indirect:context->connection[0 .. '+count+'-1].interface;',r'  ensures \result==\null;']
if args.mode!='guarded':
 reads='context->connection[0 .. '+count+'-1],*clientIpAddr';lines+=[' behavior search:','  assumes '+need+';',r'  assigns \result \from context,'+reads+',indirect:context,indirect:interface,indirect:clientIpAddr,indirect:clientPort,indirect:context->connection[0 .. '+count+'-1],indirect:*clientIpAddr;',r'  ensures \result==\null ==> (\forall integer j;0<=j<'+count+' ==> !'+match+');',r'  ensures \result!=\null ==> (\exists integer j;0<=j<'+count+r' && \result==&context->connection[j] && '+match+' && (\\forall integer k;0<=k<j ==> !tftpLookupMatches(context,interface,clientIpAddr,clientPort,k)));']
if args.mode!='guarded':lines += ['  ensures (\\forall integer j;0<=j<'+count+' ==> !'+match+') ==> \\result==\\null;']
lines += [' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
files=['tftp/tftp_server_misc.c','tftp/tftp_server_misc.h','core/net.h','core/net_misc.h','core/ip.c','core/ip.h'];headers=[x for x in files if x.endswith('.h')]
for name in files:
 old=(r/name).read_text();s=old
 if name in ['tftp/tftp_server_misc.c','tftp/tftp_server_misc.h']:
  i=s.index('TftpClientConnection *'+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 if name in ['core/ip.c','core/ip.h']:
  i=s.index('bool_t ipCompAddr(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 if name=='tftp/tftp_server_misc.c':
  import inventory
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];inv=r'/*@ loop invariant bounds: 0<=i<=TFTP_SERVER_MAX_CONNECTIONS;'+ '\n'+r' loop invariant init: \initialized(&i);'+'\n'
  if args.mode!='guarded':inv+=r' loop invariant prefix: \forall integer j;0<=j<i ==> !tftpLookupMatches(context,interface,clientIpAddr,clientPort,j);'+'\n'
  inv+=r' loop assigns i,connection;'+'\n'+r' loop variant TFTP_SERVER_MAX_CONNECTIONS-i; */'+'\n   ';body=body.replace('for(i = 0;',inv+'for(i = 0;')
  if args.mode=='guarded':body=body.replace('//Matching connection found?',r'/*@ assert excluded_comparison: connection->interface!=interface; */'+'\n         //Matching connection found?')
  if args.mode!='guarded':body=body.replace('return connection;',r'/*@ assert found_nonnull: connection!=\null; */'+'\n            '+r'/*@ assert found_match: tftpLookupMatches(context,interface,clientIpAddr,clientPort,i); */'+'\n            return connection;')
  s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in headers:s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 dest=view/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'core/net.h')+'"\n#include "tftp/tftp_server.h"\n'+pred+'#include "'+str(view/'tftp/tftp_server_misc.h')+'"\n')
checks={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='tftp/tftp_server_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'tftp/tftp_server_misc.c');new=subprocess.check_output(a);assert old==new;checks['tftp/tftp_server_misc.c']={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define TFTP_SERVER_SUPPORT ENABLED' in macros and '#define IPV4_SUPPORT ENABLED' in macros and '#define IPV6_SUPPORT ENABLED' in macros
entry=w/'entry.c';body=r"""TftpServerContext context;NetInterface iface;IpAddr query;TftpClientConnection *found;
 context.connection[0].state=TFTP_STATE_CLOSED;context.connection[1].state=TFTP_STATE_CLOSED;context.connection[0].interface=NULL;context.connection[1].interface=NULL;
 found=tftpServerFindConnection(&context,NULL,NULL,0);/*@ assert closed: found==\null; */
 /*@ assert unused: !\initialized(&context.connection[0].clientIpAddr.length); */
 context.connection[0].state=TFTP_STATE_READING;context.connection[0].interface=&iface;
 found=tftpServerFindConnection(&context,NULL,NULL,65535);/*@ assert wrong_interface: found==\null; */
 /*@ assert unread_address: !\initialized(&context.connection[0].clientIpAddr.length); */
"""
if args.mode!='guarded':body+=r"""query.length=4;query.ipv4Addr=0x12345678;context.connection[0].clientIpAddr.length=4;context.connection[0].clientIpAddr.ipv4Addr=0x12345678;context.connection[0].clientPort=123;
 found=tftpServerFindConnection(&context,&iface,&query,123);/*@ assert first: found==&context.connection[0]; */
 context.connection[1].state=TFTP_STATE_WRITING;context.connection[1].interface=&iface;context.connection[1].clientIpAddr.length=4;context.connection[1].clientIpAddr.ipv4Addr=0x12345678;context.connection[1].clientPort=123;
 found=tftpServerFindConnection(&context,&iface,&query,123);/*@ assert duplicate_first: found==&context.connection[0]; */
 context.connection[0].clientPort=124;
 found=tftpServerFindConnection(&context,&iface,&query,123);/*@ assert second: found==&context.connection[1]; */
 query.length=18446744073709551615ULL;
 found=tftpServerFindConnection(&context,&iface,&query,123);/*@ assert invalid_length: found==\null; */
 query.length=0;context.connection[1].clientIpAddr.length=0;
 found=tftpServerFindConnection(&context,&iface,&query,123);/*@ assert unspecified: found==&context.connection[1]; */
"""
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'tftp/tftp_server_misc.c')+'"\n#include <__fc_builtin.h>\n_Static_assert(TFTP_SERVER_MAX_CONNECTIONS==2,"Default two-slot table");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('tftp/tftp_server_misc.c')]=str(view/'tftp/tftp_server_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];
a[a.index('-then'):a.index('-then')]=[str(view/'core/ip.c'),'-inline-calls','ipCompAddr'];ev[ev.index('-main'):ev.index('-main')]=[str(view/'core/ip.c'),'-inline-calls','ipCompAddr'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={r/name for name in ['tftp/tftp_server_misc.c','tftp/tftp_server_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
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
