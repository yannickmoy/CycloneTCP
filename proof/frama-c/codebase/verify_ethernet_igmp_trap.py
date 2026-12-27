"""Investigate Ethernet IGMP recognition and its actual IPv4 classifier."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--target',choices=['ethernet','ipv4'],default='ethernet');p.add_argument('--mode',choices=['general','guarded'],default='general');p.add_argument('--entry',choices=['concrete','wrapper'],default='concrete');p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--context',choices=['full','target'],default='full');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';fn='ethTrapIgmpPacket' if args.target=='ethernet' else 'ipv4TrapIgmpPacket';source='core/ethernet_misc.c' if args.target=='ethernet' else 'ipv4/ipv4_misc.c';profile=run/source.replace('/','__');target=profile/fn;need='ethIgmpNeedsPayload(header,length)';unfrag='igmpTrapUnfragmented(header)';multi='igmpTrapMulticast(header)'
pred=r'''/*@
 logic integer igmpTrapHost16(uint16_t value) = (uint16_t) SWAPINT16(value);
 predicate igmpTrapUnfragmented{L}(Ipv4Header *h) = (igmpTrapHost16(h->fragmentOffset) & 16383)==0;
 predicate igmpTrapMulticast{L}(Ipv4Header *h) = (h->destAddr & IPV4_MULTICAST_MASK)==IPV4_MULTICAST_PREFIX;
 predicate igmpTrapRecognized{L}(Ipv4Header *h) = igmpTrapUnfragmented(h) && igmpTrapMulticast(h) && h->protocol==IPV4_PROTOCOL_IGMP;
 predicate ethIgmpNeedsPayload{L}(EthHeader *h,size_t length) = (h->destAddr.b[0] & 1)!=0 && igmpTrapHost16(h->type)==ETH_TYPE_IPV4 && length>=sizeof(Ipv4Header);
*/
'''
if args.target=='ipv4':
 lines=[r' requires \valid_read(&header->fragmentOffset);',r' requires \initialized(&header->fragmentOffset);',' requires '+unfrag+r' ==> \valid_read(&header->destAddr);',' requires '+unfrag+r' ==> \initialized(&header->destAddr);',' requires '+unfrag+' && '+multi+r' ==> \valid_read(&header->protocol);',' requires '+unfrag+' && '+multi+r' ==> \initialized(&header->protocol);',r' terminates \true;',r' exits \false;',r' ensures \result==(igmpTrapRecognized(header)?TRUE:FALSE);',' behavior fragmented:','  assumes !'+unfrag+';',r'  assigns \result \from indirect:header,indirect:header->fragmentOffset;',' behavior unicast:','  assumes '+unfrag+' && !'+multi+';',r'  assigns \result \from indirect:header,indirect:header->fragmentOffset,indirect:header->destAddr;',' behavior protocol:','  assumes '+unfrag+' && '+multi+';',r'  assigns \result \from header->protocol,indirect:header,indirect:header->fragmentOffset,indirect:header->destAddr,indirect:header->protocol;']
else:
 lines=[r' requires \valid_read(&header->destAddr.b[0]);',r' requires \initialized(&header->destAddr.b[0]);',r' requires (header->destAddr.b[0] & 1)!=0 ==> \valid_read(&header->type);',r' requires (header->destAddr.b[0] & 1)!=0 ==> \initialized(&header->type);']
 if args.mode=='guarded':lines+=[' requires !'+need+';']
 else:
  packet='((Ipv4Header*)data)';guard=need
  for field in ['fragmentOffset','destAddr','protocol']:
   if field=='destAddr':guard=need+' && igmpTrapUnfragmented('+packet+')'
   if field=='protocol':guard+=' && igmpTrapMulticast('+packet+')'
   lines += [' requires '+guard+r' ==> \valid_read(&'+packet+'->'+field+');',' requires '+guard+r' ==> \initialized(&'+packet+'->'+field+');']
 lines += [r' terminates \true;',r' exits \false;',' behavior guarded:','  assumes !'+need+';',r'  assigns \result \from indirect:header,indirect:header->destAddr.b[0],indirect:header->type,indirect:length;',r'  ensures \result==FALSE;']
 if args.mode!='guarded':lines += [' behavior inspect:','  assumes '+need+';',r'  assigns \result \from ((Ipv4Header*)data)->fragmentOffset,((Ipv4Header*)data)->destAddr,((Ipv4Header*)data)->protocol,indirect:header,indirect:header->destAddr.b[0],indirect:header->type,indirect:length,indirect:data,indirect:((Ipv4Header*)data)->fragmentOffset,indirect:((Ipv4Header*)data)->destAddr,indirect:((Ipv4Header*)data)->protocol;',r'  ensures \result==(igmpTrapRecognized((Ipv4Header*)data)?TRUE:FALSE);']
lines += [' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
files=['core/ethernet_misc.c','core/ethernet_misc.h','ipv4/ipv4_misc.c','ipv4/ipv4_misc.h'];headers=[x for x in files if x.endswith('.h')]
for name in files:
 old=((args.baseline_tree.resolve() if args.baseline_tree else r)/name).read_text();s=old
 if name in [source,source[:-1]+'h']:
  i=s.index('bool_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 if args.target=='ethernet' and name in ['ipv4/ipv4_misc.c','ipv4/ipv4_misc.h']:
  i=s.index('bool_t ipv4TrapIgmpPacket(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 if name==source and args.target=='ethernet' and args.mode=='guarded':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']].replace('flag = ipv4TrapIgmpPacket',r'/*@ assert excluded_payload: \false; */'+'\n         flag = ipv4TrapIgmpPacket');s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in headers:s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 dest=view/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();s=old;i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');dest=view/'common'/name;dest.parent.mkdir(exist_ok=True);dest.write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n'+pred+''.join('#include "'+str(view/h)+'"\n' for h in headers))
checks={}
for name in ['core/ethernet_misc.c','ipv4/ipv4_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=name;old=subprocess.check_output(a);a[-1]=str(view/name);new=subprocess.check_output(a);assert old==new;checks[name]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define IPV4_SUPPORT ENABLED' in macros and '#define ETH_SUPPORT ENABLED' in macros and '#define _CPU_BIG_ENDIAN' not in macros
entry=w/'entry.c'
if args.target=='ipv4':body=r'''Ipv4Header header;bool_t flag;
 header.fragmentOffset=0x0020;
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert fragmented: flag==FALSE && !\initialized(&header.destAddr) && !\initialized(&header.protocol); */
 header.fragmentOffset=0;header.destAddr=0x0100007f;
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert unicast: flag==FALSE && !\initialized(&header.protocol); */
 header.destAddr=0x010000e0;header.protocol=2;
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert recognized: flag==TRUE; */
 header.protocol=17;
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert other_protocol: flag==FALSE; */
 header.fragmentOffset=0x00c0;header.protocol=2;
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert ignored_flags: flag==TRUE; */
 /*@ assert unused: !\initialized(&header.totalLength) && !\initialized(&header.headerChecksum); */
'''
else:
 body=r'''EthHeader header;bool_t flag;header.destAddr.b[0]=0;
 flag=ethTrapIgmpPacket(&header,NULL,18446744073709551615ULL);
 /*@ assert unicast: flag==FALSE && !\initialized(&header.type); */
 header.destAddr.b[0]=1;header.type=0xdd86;
 flag=ethTrapIgmpPacket(&header,NULL,18446744073709551615ULL);
 /*@ assert wrong_type: flag==FALSE; */
 header.type=0x0008;size_t shortLength=Frama_C_interval(0,19);
 flag=ethTrapIgmpPacket(&header,NULL,shortLength);
 /*@ assert short_payload: flag==FALSE; */
 /*@ assert unused_ethernet: !\initialized(&header.srcAddr.b[0]) && !\initialized(&header.destAddr.b[1]); */
'''
 if args.mode!='guarded':body+=r'''Ipv4Header packet;packet.fragmentOffset=0;packet.destAddr=0x010000e0;packet.protocol=2;
 flag=ethTrapIgmpPacket(&header,(uint8_t*)&packet,20);
 /*@ assert recognized: flag==TRUE; */
 flag=ethTrapIgmpPacket(&header,(uint8_t*)&packet,18446744073709551615ULL);
 /*@ assert large_length: flag==TRUE; */
 packet.fragmentOffset=0x0020;
 flag=ethTrapIgmpPacket(&header,(uint8_t*)&packet,20);
 /*@ assert fragmented: flag==FALSE; */
 /*@ assert unused_ipv4: !\initialized(&packet.totalLength) && !\initialized(&packet.headerChecksum); */
'''
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/source)+'"\n#include <__fc_builtin.h>\n_Static_assert(sizeof(Ipv4Header)==20 && sizeof(EthHeader)==14,"Reviewed packed headers");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
if args.entry=='wrapper':
 if args.target=='ipv4':signature='bool_t proofEvaGeneratedEntry(Ipv4Header *header)';call='ipv4TrapIgmpPacket(header)'
 else:signature='bool_t proofEvaGeneratedEntry(EthHeader *header,uint8_t *data,size_t length)';call='ethTrapIgmpPacket(header,data,length)'
 entry.write_text('#include "'+str(view/source)+'"\n'+spec+signature+' { return '+call+'; }\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index(source)]=str(view/source)
def clean(cmd):
 out=[];skip=False
 for x in cmd:
  if skip:skip=False;continue
  if x=='-inline-calls':skip=True;continue
  if x in ['-inline-stmt-contracts','-wp-split',str(r.parent/'Common/cpu_endian.c')] or x.endswith('/interfaces/callee-contracts.c'):continue
  out.append(x)
 return out
a=clean(a);a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a[a.index('-rte-initialized')+1]=fn;a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=clean(shlex.split(eva_src.read_text()));ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
units=[str(view/'common/cpu_endian.c')]+([str(view/'ipv4/ipv4_misc.c')] if args.target=='ethernet' else []);inline='swapInt16'+(',ipv4TrapIgmpPacket' if args.target=='ethernet' else '');a[a.index('-then'):a.index('-then')]=units+['-inline-calls',inline];ev[ev.index('-main'):ev.index('-main')]=units+['-inline-calls',inline]
extra={r/name for name in files}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+('' if args.context=='target' else ',proofEvaGeneratedEntry');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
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
