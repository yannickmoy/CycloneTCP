"""Investigate ancillary-header traversal, guarded reads and alignment arithmetic."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['general','rejected'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);fn='socketCmsgNextHdr';profile=run/'core__bsd_socket_misc.c';target=profile/fn;both=r'msg!=\null && cmsg!=\null';reads=both+' && cmsg->cmsg_len>=sizeof(CMSGHDR)';active=reads+' && cmsg->cmsg_len<=msg->msg_controllen';delta=r'(\offset(cmsg)-\offset(msg->msg_control))';stride='(4*((cmsg->cmsg_len+3)/4))';n='('+delta+'+'+stride+')'
lines=[' requires '+both+r' ==> \valid_read(&cmsg->cmsg_len);',' requires '+both+r' ==> \initialized(&cmsg->cmsg_len);',' requires '+reads+r' ==> \valid_read(&msg->msg_controllen);',' requires '+reads+r' ==> \initialized(&msg->msg_controllen);']
if args.mode=='rejected':lines += [' requires !('+active+');']
else:
 lines += [' requires '+active+r' ==> \valid_read(&msg->msg_control);',' requires '+active+r' ==> \initialized(&msg->msg_control);',' requires '+active+r' ==> \object_pointer((char*)msg->msg_control);',' requires '+active+r' ==> \valid_read((uint8_t*)msg->msg_control+(0 .. msg->msg_controllen-1));',' requires '+active+r' ==> \base_addr(cmsg)==\base_addr(msg->msg_control);',' requires '+active+' ==> 0<='+delta+'<=msg->msg_controllen-sizeof(CMSGHDR);',' requires '+active+' ==> cmsg->cmsg_len<=msg->msg_controllen-'+delta+';',' requires '+active+' ==> msg->msg_controllen<=9223372036854775807;']
lines += [r' terminates \true;',r' exits \false;',' behavior null_arg:','  assumes !('+both+');',r'  assigns \result \from indirect:msg,indirect:cmsg;',r'  ensures \result==\null;',' behavior short_header:','  assumes '+both+' && cmsg->cmsg_len<sizeof(CMSGHDR);',r'  assigns \result \from indirect:msg,indirect:cmsg,indirect:cmsg->cmsg_len;',r'  ensures \result==\null;',' behavior excessive_header:','  assumes '+reads+' && cmsg->cmsg_len>msg->msg_controllen;',r'  assigns \result \from indirect:msg,indirect:cmsg,indirect:cmsg->cmsg_len,indirect:msg->msg_controllen;',r'  ensures \result==\null;']
if args.mode=='general':
 lines += [' behavior traversal:','  assumes '+active+';',r'  assigns \result \from msg->msg_control,cmsg,cmsg->cmsg_len,indirect:msg,indirect:cmsg,indirect:msg->msg_control,indirect:cmsg->cmsg_len,indirect:msg->msg_controllen;','  ensures '+n+r'+sizeof(CMSGHDR)>msg->msg_controllen ==> \result==\null;','  ensures '+n+r'+sizeof(CMSGHDR)<=msg->msg_controllen ==> \result==(CMSGHDR*)((uint8_t*)msg->msg_control+'+n+');']
lines += [' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['core/bsd_socket_misc.c','core/bsd_socket.h']:
 old=(r/name).read_text();i=old.index('struct cmsghdr *'+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if name.endswith('.c') and args.mode=='rejected':s=s.replace('//Offset to the next ancillary data header',r'/*@ assert excluded_traversal: \false; */'+'\n         //Offset to the next ancillary data header')
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/bsd_socket.h"','#include "'+str(view/'core/bsd_socket.h')+'"');(view/name).write_text(s)
checks={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/bsd_socket_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/bsd_socket_misc.c');new=subprocess.check_output(a);assert old==new;checks['core/bsd_socket_misc.c']={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define BSD_SOCKET_SUPPORT ENABLED' in macros
entry=w/'entry.c';body=r"""MSGHDR msg;CMSGHDR current;CMSGHDR *result;
 result=socketCmsgNextHdr(NULL,NULL);/*@ assert null_pair: result==\null; */
 result=socketCmsgNextHdr(&msg,NULL);/*@ assert null_header: result==\null; */
 result=socketCmsgNextHdr(NULL,&current);/*@ assert null_message: result==\null; */
 current.cmsg_len=Frama_C_unsigned_long_long_interval(0,15);
 result=socketCmsgNextHdr(&msg,&current);/*@ assert short_header: result==\null; */
 /*@ assert untouched_message: !\initialized(&msg.msg_controllen); */
 current.cmsg_len=18446744073709551615ULL;msg.msg_controllen=18446744073709551614ULL;
 result=socketCmsgNextHdr(&msg,&current);/*@ assert excessive_header: result==\null; */
 /*@ assert unread_control: !\initialized(&msg.msg_control); */
"""
if args.mode=='general':body+=r"""CMSGHDR headers[4];headers[0].cmsg_len=16;msg.msg_control=headers;msg.msg_controllen=sizeof(headers);
 result=socketCmsgNextHdr(&msg,&headers[0]);/*@ assert next_header: result==&headers[1]; */
 headers[0].cmsg_len=64;
 result=socketCmsgNextHdr(&msg,&headers[0]);/*@ assert exhausted: result==\null; */
 /*@ assert partial_headers: !\initialized(&headers[0].cmsg_level) && !\initialized(&headers[1].cmsg_len); */
"""
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/bsd_socket_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/bsd_socket_misc.c')]=str(view/'core/bsd_socket_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];extra={r/name for name in ['core/bsd_socket_misc.c','core/bsd_socket.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
