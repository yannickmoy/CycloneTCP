"""Read exact ordinary caller diagnostics; no solver rerun or synthetic schedule."""
from pathlib import Path
import argparse,json,hashlib,collections,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();d=e/'callers1/modular-icmpv6SendErrorMessage';assert not a.out.exists();assert json.loads((e/'callers1-full/freeze.json').read_text())['unchanged'];assert json.loads((e/'callers1-full/status.json').read_text())['exit']==0
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
log=d/'analysis.log';text=log.read_text(errors='replace');report=d/'report.json';goals=json.loads(report.read_text()) if report.exists() else None
summary=None
if goals is not None:
 assert isinstance(goals,list)
 for g in goals:assert isinstance(g['passed'],bool) and g['passed']==(g['verdict']=='valid')
 assert len({(g['goal'],g.get('behavior')) for g in goals})==len(goals)
 summary={'total':len(goals),'passed':sum(g['passed'] for g in goals),'verdict_counts':dict(collections.Counter(g['verdict'] for g in goals)),'report_sha256':sha(report),'qualification':'Nonempty successful export required for completed partial evidence; empty reports do not certify selection.'}
markers=['unbound variable in of_term','Neither code nor specification for function fprintf','variadic call detected. Using only 2 argument(s).','unsupported','initialization']
result={'reviewed':False,'accepted':False,'certified':False,'caller':'icmpv6SendErrorMessage','analysis_status':json.loads((d/'analysis.status.json').read_text()),'analysis_log':str(log),'analysis_log_sha256':sha(log),'report_exists':report.exists(),'wp_summary':summary,'diagnostic_line_counts':{m:sum(m in line for line in text.splitlines()) for m in markers},'matching_raw_lines':{m:[line for line in text.splitlines() if m in line] for m in markers},'scope':'Actual original caller is separately selected; no allocation, source-selection, checksum, concat, logger, send or lifetime closure is inferred from primary/context/native results. Functional checksum only.','no_general_caller_claim':True}
with a.out.open('x') as f:json.dump(result,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
print(json.dumps({'caller':result['caller'],'wp_summary':summary,'diagnostic_line_counts':result['diagnostic_line_counts']},indent=2))
