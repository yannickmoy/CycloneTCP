"""Verify actual errno helper and scope its empty-hook proof contract."""
import pathlib,shlex,sys,json,argparse,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__bsd_socket_options.c';d=profile/'socketSetIpv6MulticastLoopOption';src=d/'command.txt';a=shlex.split(src.read_text());native=profile/'native-command.txt';model=r/'proof/frama-c/models/bsd_errno_default.h'
positive=out/'default.c';positive.write_text('#include "proof/frama-c/models/bsd_errno_default.h"\n')
hook=out/'hook.c';hook.write_text('static unsigned proof_errno;\n#define BSD_SOCKET_SET_ERRNO(e) (proof_errno=(e))\n#include "core/bsd_socket_misc.c"\n#include <assert.h>\n#include <stdint.h>\n#include <limits.h>\nint main(void){Socket s;socketSetErrnoCode(0,EFAULT);assert(proof_errno==EFAULT);socketSetErrnoCode(&s,EINVAL);assert(s.errnoCode==EINVAL && proof_errno==EINVAL);uint_t codes[]={0,INT_MAX,(uint_t)INT_MAX+1,UINT_MAX};for(unsigned i=0;i<4;i++){socketSetErrnoCode(0,codes[i]);assert(proof_errno==codes[i]);socketSetErrnoCode(&s,codes[i]);assert((uint_t)s.errnoCode==codes[i] && proof_errno==codes[i]);}}\n')
negative=out/'nonempty_hook.c';negative.write_text('static unsigned proof_errno;\n#define BSD_SOCKET_SET_ERRNO(e) (proof_errno=(e))\n#include "proof/frama-c/models/bsd_errno_default.h"\n')
extra={src,native,run/'why3.conf',profile/'config/net_config.h',pathlib.Path(__file__).resolve(),positive,hook,negative,model}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='socketSetErrnoCode,netLock,netUnlock,osAcquireMutex,osReleaseMutex'
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session')
try:
 v.command_run(a,out)
 n=shlex.split(native.read_text());n[-1]=str(positive);v.command_run(n,out,'default-guard')
 n[-1]=str(negative);v.write_json(out/'custom-guard.argv.json',n)
 with (out/'custom-guard.log').open('w') as stream:failure=subprocess.run(n,cwd=r,stdout=stream,stderr=subprocess.STDOUT)
 assert failure.returncode!=0 and 'proof requires empty BSD_SOCKET_SET_ERRNO expansion' in (out/'custom-guard.log').read_text()
 n[-1]=str(hook);n.remove('-fsyntax-only');n+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Wl,--gc-sections','-o',str(out/'hook')];v.command_run(n,out,'hook-compile');v.command_run([str(out/'hook')],out,'hook-run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions','socketSetErrnoCode','netLock','netUnlock','osAcquireMutex','osReleaseMutex','--allow-no-rte','osAcquireMutex','osReleaseMutex']));v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'default_hook_guard_passes':True,'nonempty_hook_guard_rejected':True,'actual_custom_hook_calls':10,'scope':'Actual core/bsd_socket_misc.c body; new helper posts checked independently. Proof-local compile-time guard requires empty BSD_SOCKET_SET_ERRNO expansion. Nonempty hook changes state and is rejected by proof profile, not erased.'});print('Actual errno and no-RTOS lock/mutex helpers',len(g),'valid; default/custom hook controls pass')
