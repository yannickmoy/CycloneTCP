"""Independent WP and caller replay with three address slots and two DNS slots."""
import argparse,pathlib,json,sys,shlex,csv,collections,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();d=run/'dhcp__dhcp_client_misc.c/dhcpClientResetConfig';src=d/'command.txt';ev=d/'eva/dhcpClientResetConfig/command.txt';entry=d/'eva/dhcpClientResetConfig/entry.c';extra={pathlib.Path(__file__).resolve(),src,ev,entry,run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);status={}
def configure(a):
 i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -DIPV4_ADDR_LIST_SIZE=3 -DIPV4_DNS_SERVER_LIST_SIZE=2';return a
try:
 wp=configure(shlex.split(src.read_text()));wp[wp.index('-wp-report-json')+1]=str(out/'report.json');wp[wp.index('-wp-session')+1]=str(out/'session');v.command_run(wp,out,'independent')
 a=configure(shlex.split(ev.read_text()));a[a.index('-report-csv')+1]=str(out/'eva-properties.csv');a[a.index('-save')+1]=str(out/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=['-no-eva']+wp[wp.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]='dhcpClientResetConfig,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(out/'caller-report.json');c[c.index('-wp-session')+1]=str(out/'caller-session');c[c.index('-wp-script')+1]='init';c+=['-then','-report','-report-csv',str(out/'properties.csv')];v.command_run(a+['-then']+c,out,'caller')
except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(out/'status.json',status);assert before==after
for name in ['report.json','caller-report.json']:
 p=out/name
 if p.exists():
  goals=json.load(p.open());print(name,len(goals),sum(x['passed'] for x in goals))
p=out/'properties.csv'
if p.exists():
 rows=list(csv.DictReader(p.open(),delimiter='\t'));rows=[x for x in rows if x['function'] in ['dhcpClientResetConfig','proofEvaGeneratedEntry']];v.write_json(out/'selected-properties.json',rows);print('selected',dict(collections.Counter(x['status'] for x in rows)))
if status.get('error'):raise SystemExit(status['error'])
