"""Recheck the actual swapInt32 helper used by IPv4 prefix length."""
import pathlib,shlex,sys,json,argparse,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();d=run/'ipv4__ipv4_misc.c/ipv4GetPrefixLength';src=d/'command.txt';a=shlex.split(src.read_text());extra={src,run/'why3.conf',d.parent/'config/net_config.h'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='swapInt32'
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session')
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions','swapInt32','--allow-no-rte','swapInt32']));v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'scope':'Actual pinned Common/cpu_endian.c swapInt32 body. No-direct-RTE exception: unsigned masks and fixed in-range shifts only. No added helper assumption.'});print('swapInt32',len(g),'valid')
