"""Reproduce the signed/unsigned event-alias model counterexample with native and inlined controls."""
import argparse,pathlib,json,sys,re,shlex,subprocess,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--baseline-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();w=args.out.resolve();w.mkdir();base=args.baseline_run.resolve();run=args.run.resolve();profile=run/'core__net.c';fn='tcpUpdateEvents'
spec=r'''/*@
 requires \valid(socket);
 requires \initialized(&socket->state) && socket->state==TCP_STATE_CLOSED;
 requires \initialized(&socket->interface) && \valid(socket->interface);
 requires \separated(socket,socket->interface);
 requires \initialized(&socket->eventMask) && socket->eventMask==SOCKET_EVENT_LINK_DOWN;
 requires \initialized(&socket->interface->linkState) && socket->interface->linkState==FALSE;
 requires \initialized(&socket->userEvent);
 requires \base_addr(socket->userEvent)==\base_addr(&socket->interface->linkState);
 requires \offset(socket->userEvent)==\offset(&socket->interface->linkState);
 requires \valid(socket->userEvent);
 terminates \true;
 exits \false;
 assigns socket->eventFlags,socket->event,*socket->userEvent;
 ensures negative_link_preservation: socket->interface->linkState==FALSE;
*/'''
for mode in ['modular','inlined','inlined-full','false-control']:
 d=w/mode;d.mkdir();view=d/'view';view.mkdir()
 for file in ['tcp_misc.c','tcp_misc.h']:
  old=(r/'core'/file).read_text();i=old.index('void '+fn+'(');start=old.rfind('/*@',0,i);end=old.index('*/',start)+2;assert not old[end:i].strip();s=old[:start]+spec+'\n'+old[i:]
  if mode=='false-control':s=s.replace(r'ensures negative_link_preservation: socket->interface->linkState==FALSE;',r'ensures negative_link_preservation: \false;')
  assert v.verify.tokens(old)==v.verify.tokens(s)
  if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view.resolve()/"tcp_misc.h"}"')
  (view/file).write_text(s)
 common=r/'proof/frama-c/models/common_helpers.h';s=common.read_text()
 if mode!='modular':
  i=s.index('void osSetEvent(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+s[end:];assert v.verify.tokens(common.read_text())==v.verify.tokens(s)
 commonview=view/'common_helpers.h';commonview.write_text(s)
 a=json.load((base/'independent/command.json').open());a=[str((view/'tcp_misc.c').resolve()) if x==str((base/'view/tcp_misc.c').resolve()) else x.replace(str(common),str(commonview.resolve())) if x.startswith('-cpp-extra-args=') else x for x in a];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session');a+=['-wp-no-split-switch']
 if mode!='inlined-full':a+=['-wp-prop','negative_link_preservation']
 if mode!='modular':a[a.index('-then'):a.index('-then')]=['-inline-calls','osSetEvent']
 extra={pathlib.Path(__file__),base/'independent/command.json',run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  v.command_run(a,d);g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];v.write_json(d/'result.json',{'goals':g,'false_claim_proved':all(x['passed'] for x in g if 'negative_link_preservation' in x['goal']),'all_goals_passed':all(x['passed'] for x in g)});assert any('negative_link_preservation' in x['goal'] for x in g);print(mode,sum(x['passed'] for x in g),len(g),'false claim proved?',all(x['passed'] for x in g if 'negative_link_preservation' in x['goal']),flush=True)
  parse=a[:a.index('-then')]+['-print','-ocode',str(d/'parsed.c')];v.command_run(parse,d,'parse')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
_Static_assert(sizeof(OsEvent)==sizeof(bool_t),"Reviewed scalar widths");
_Static_assert(__builtin_types_compatible_p(OsEvent,unsigned int) && __builtin_types_compatible_p(bool_t,int),"Corresponding unsigned and signed integer types");
int main(void){Socket s,expected;NetInterface iface,expected_iface;memset(&s,0x39,sizeof s);memset(&iface,0x75,sizeof iface);s.state=TCP_STATE_CLOSED;s.interface=&iface;s.eventMask=SOCKET_EVENT_LINK_DOWN;s.event=FALSE;iface.linkState=FALSE;s.userEvent=(OsEvent *)&iface.linkState;memcpy(&expected,&s,sizeof s);memcpy(&expected_iface,&iface,sizeof iface);expected.eventFlags=SOCKET_EVENT_LINK_DOWN;expected.event=TRUE;expected_iface.linkState=TRUE;tcpUpdateEvents(&s);assert(!memcmp(&s,&expected,sizeof s) && !memcmp(&iface,&expected_iface,sizeof iface));assert(iface.linkState==TRUE && iface.linkState!=FALSE);puts("Actual signed linkState changed from 0 to 1 through its corresponding unsigned OsEvent alias; complete frames passed.");}
''')
src=profile/'native-command.txt';extra={pathlib.Path(__file__),control,src,profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str((w/'control').resolve())],w,'run');print((w/'run.log').read_text(),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
