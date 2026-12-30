"""Read-only actual own-post versus earlier-runtime-cut distinction, including old-reader diagnostic."""
from pathlib import Path
import argparse,hashlib,importlib.util,json
from validate import stream_log,recognized_target_exit
p=argparse.ArgumentParser();p.add_argument('--old-reader',type=Path,required=True);p.add_argument('--absent-log',type=Path,required=True);p.add_argument('--foreign-log',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists()
s=importlib.util.spec_from_file_location('preserved_v2_reader',a.old_reader);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);rows=[]
for name,log,want in [('absent',a.absent_log,False),('foreign',a.foreign_log,True)]:
 old=m.stream_log(log);new=stream_log(log);assert bool(new['runtime_cut_lines'])is want;assert any("assertion 'negative_post' got status invalid"in x for x in new['named_false_alarm_lines']);assert recognized_target_exit([b for b in new['target_end_blocks']if b['function']=='dnsSdResponderParseAnRecord'])
 if name=='absent':assert old['runtime_cut_lines'] and all("assertion 'negative_post'"in x for x in old['runtime_cut_lines'])
 rows.append({'name':name,'log':str(log),'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),'old_runtime_cuts':old['runtime_cut_lines'],'new_runtime_cuts':new['runtime_cut_lines'],'expected_earlier_cut':want,'old_absent_classification_incorrect':name=='absent'})
a.out.write_text(json.dumps({'old_reader':str(a.old_reader),'old_reader_sha256':hashlib.sha256(a.old_reader.read_bytes()).hexdigest(),'observations':rows,'scope':'Reader correction only. Named post failure is distinct from an earlier invalid runtime branch. Exact raw source/line/CSV binding remains required by full validation.'},indent=2)+'\n')
