"""Verify actual errno helper and scope its empty-hook proof contract."""
import pathlib,shlex,sys,json,argparse,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';d=profile/'socketSetSoRcvBufOption';src=d/'command.txt';a=shlex.split(src.read_text());native=profile/'native-command.txt';model=r/'proof/frama-c/models/bsd_errno_default.h'
positive=out/'default.c';positive.write_text('#include "proof/frama-c/models/bsd_errno_default.h"\n')
hook=out/'hook.c';hook.write_text('static unsigned proof_errno;\n#define BSD_SOCKET_SET_ERRNO(e) (proof_errno=(e))\n#include "core/bsd_socket_misc.c"\n#include <assert.h>\n#include <stdint.h>\n#include <limits.h>\nint main(void){Socket s;socketSetErrnoCode(0,EFAULT);assert(proof_errno==EFAULT);socketSetErrnoCode(&s,EINVAL);assert(s.errnoCode==EINVAL && proof_errno==EINVAL);uint_t codes[]={0,INT_MAX,(uint_t)INT_MAX+1,UINT_MAX};for(unsigned i=0;i<4;i++){socketSetErrnoCode(0,codes[i]);assert(proof_errno==codes[i]);socketSetErrnoCode(&s,codes[i]);assert((uint_t)s.errnoCode==codes[i] && proof_errno==codes[i]);}}\n')
negative=out/'nonempty_hook.c';negative.write_text('static unsigned proof_errno;\n#define BSD_SOCKET_SET_ERRNO(e) (proof_errno=(e))\n#include "proof/frama-c/models/bsd_errno_default.h"\n')
timeout_model=r/'proof/frama-c/models/bsd_receive_buffer_helpers.h'
timeout_guard=out/'timeout-default.c';timeout_guard.write_text('#include "proof/frama-c/models/bsd_receive_buffer_helpers.h"\n')
scope_guard=out/'wrong-backend.c';scope_guard.write_text('#include "core/net.h"\n#undef _OS_PORT_NONE_H\n#include "proof/frama-c/models/bsd_receive_buffer_helpers.h"\n')
bad_model=out/'negative-timeout.h';candidate=timeout_model.read_text();assert candidate.count('ensures socket->rxBufferSize==size;')==1;bad_model.write_text(candidate.replace('ensures socket->rxBufferSize==size;','ensures socket->rxBufferSize!=size;'))
negative_out=out/'negative';negative_out.mkdir()
extra={src,native,run/'why3.conf',profile/'config/net_config.h',pathlib.Path(__file__).resolve(),positive,hook,negative,model,timeout_model,timeout_guard,scope_guard,bad_model,run/'run-inputs.json'}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='socketSetErrnoCode,socketSetRxBufferSize,tcpGetState,tcpComputeWindowScaleFactor,netLock,netUnlock,osAcquireMutex,osReleaseMutex'
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a+=['-then','-print','-ocode',str(out/'parsed.c')]
try:
 v.command_run(a,out)
 tn=shlex.split(native.read_text());tn[-1]=str(timeout_guard);v.command_run(tn,out,'timeout-guard')
 tn[-1]=str(scope_guard);v.write_json(out/'scope-guard.argv.json',tn)
 with (out/'scope-guard.log').open('w') as stream:scope_failure=subprocess.run(tn,cwd=r,stdout=stream,stderr=subprocess.STDOUT)
 assert scope_failure.returncode!=0 and 'Proof receive-buffer helpers require the actual no-RTOS backend' in (out/'scope-guard.log').read_text()
 na=[];changed=0
 for arg in a:
  replacement=arg.replace(str(timeout_model),str(bad_model)).replace(str(timeout_model.relative_to(r)),str(bad_model));changed+=replacement!=arg;na.append(replacement)
 assert changed==1
 for flag in ['-wp-fct','-rte-initialized']:na[na.index(flag)+1]='socketSetRxBufferSize'
 for flag,name in [('-wp-report-json','report.json'),('-wp-session','session'),('-ocode','parsed.c')]:na[na.index(flag)+1]=str(negative_out/name)
 v.command_run(na,negative_out)
 ng=json.load((negative_out/'report.json').open());pg=json.load((out/'report.json').open());expected=[x for x in pg if x['function']=='socketSetRxBufferSize'];assert expected and len(ng)==len(expected)+1 and [x['goal'] for x in ng if not x['passed']]==['typed_socketSetRxBufferSize_accepted_ensures_3'];assert all(x['passed'] for x in ng if '_assert_rte' in x['goal'])
 check=['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(negative_out/'report.json'),str(negative_out/'command.log'),'--functions','socketSetRxBufferSize'];v.write_json(negative_out/'check-argv.json',check)
 with (negative_out/'check.log').open('w') as stream:refusal=subprocess.run(check,stdout=stream,stderr=subprocess.STDOUT)
 assert refusal.returncode!=0
 v.write_json(negative_out/'result.json',{'negative_postcondition':'socket->rxBufferSize != size','expected_positive_goal_count':len(expected),'negative_extra_postcondition_goals':1,'goals':ng,'pipeline_refused':True,'refusal_exit_code':refusal.returncode,'scope':'Isolated false functional postcondition; actual core/socket.c body unchanged. Positive helper/native controls retained. No production mutation.'})
 n=shlex.split(native.read_text());n[-1]=str(positive);v.command_run(n,out,'default-guard')
 n[-1]=str(negative);v.write_json(out/'custom-guard.argv.json',n)
 with (out/'custom-guard.log').open('w') as stream:failure=subprocess.run(n,cwd=r,stdout=stream,stderr=subprocess.STDOUT)
 assert failure.returncode!=0 and 'proof requires empty BSD_SOCKET_SET_ERRNO expansion' in (out/'custom-guard.log').read_text()
 n[-1]=str(hook);n.remove('-fsyntax-only');n+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Wl,--gc-sections','-o',str(out/'hook')];v.command_run(n,out,'hook-compile');v.command_run([str(out/'hook')],out,'hook-run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions','socketSetErrnoCode','tcpGetState','socketSetRxBufferSize','tcpComputeWindowScaleFactor','netLock','netUnlock','osAcquireMutex','osReleaseMutex','--allow-no-rte','osAcquireMutex','osReleaseMutex']));v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'default_hook_guard_passes':True,'nonempty_hook_guard_rejected':True,'actual_custom_hook_calls':10,'timeout_backend_guard_rejected':True,'negative_postcondition_control':json.load((negative_out/'result.json').open()),'scope':'Actual core/bsd_socket_misc.c and core/socket.c receive-buffer/TCP-state helpers; actual netLock/netUnlock and Common no-RTOS mutex bodies. New receive-buffer/TCP-state functional/initialization posts checked independently, with positive native controls and a false-postcondition pipeline rejection. Proof-local compile-time guard requires empty BSD_SOCKET_SET_ERRNO expansion. Nonempty hook changes state and is rejected by proof profile, not erased.'});print('Actual timeout/errno/lock/mutex helpers',len(g),'valid; default/custom hook controls pass')
