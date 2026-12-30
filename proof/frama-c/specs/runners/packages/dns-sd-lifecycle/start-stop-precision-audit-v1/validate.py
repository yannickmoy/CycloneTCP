"""Read-only matched finite precision comparison, no universal dependency claim."""
from pathlib import Path
import argparse,hashlib,importlib.util,json

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--precision',type=Path,required=True);p.add_argument('--map',type=Path,required=True);p.add_argument('--baseline-formal',type=Path,required=True);p.add_argument('--readers',type=Path,required=True);p.add_argument('--freeze',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();spec=importlib.util.spec_from_file_location('literal_reader',a.readers);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);b=json.loads((a.freeze/'inputs-before.json').read_text());assert b==json.loads((a.freeze/'inputs-after.json').read_text())and json.loads((a.freeze/'freeze.json').read_text())['unchanged'];rows=json.loads((a.precision/'schedule.json').read_text());assert rows==json.loads(a.map.read_text())['planned_schedule']and len(rows)==3;old={r['name']:r for r in json.loads((a.baseline_formal/'schedule.json').read_text())};results=[]
for row in rows:
 stage=a.precision/row['name'];assert json.loads((stage/'command.json').read_text())==row;st=json.loads((stage/'status.json').read_text());assert st['log_sha256']==h(stage/'proof.log');base_name=row['name'].replace('eva-unroll4-','eva-');base=old[base_name];expected=[x.replace(str(a.baseline_formal/base_name),str(stage))for x in base['argv']]
 if base_name!='parse':
  j=expected.index('-eva-no-skip-stdlib-specs');expected[j:j]=['-eva-min-loop-unroll','4']
 assert row['argv']==expected and row['cwd']==base['cwd'] and row['wall_seconds']==base['wall_seconds']==90
 item={'name':row['name'],'status':st,'completed':st['returncode']==0 and st['timeout']is False,'argv':row['argv'],'baseline_command_sha256':h(a.baseline_formal/base_name/'command.json')}
 csv=stage/'properties.csv'
 if csv.exists():
  table=m.rows(csv);target='dnsSdResponderStart'if row['name'].endswith('Start')else 'dnsSdResponderStop';selected=[r for r in table['rows']if r[3]==target];base_table=m.rows(a.baseline_formal/base_name/'properties.csv');base_from=[r for r in base_table['rows']if r[3]==target and r[4]=='from clause'];current_from=[r for r in selected if r[4]=='from clause'];item.update(properties=table,selected_rows=selected,from_rows=current_from,baseline_from_rows=base_from,from_rows_equal=base_from==current_from)
  text=(stage/'proof.log').read_text();item['computed_dependency_lines']=[x for x in text.splitlines()if ' FROM 'in x or 'got status unknown' in x];item['scope']='Finite actual-body comparison only; Unknown/Dead remains nonpositive. Unrolling is not a new function/domain contract or universal From proof.'
 else:item['properties_missing']=True
 results.append(item)
a.out.mkdir();(a.out/'result.json').write_text(json.dumps({'stages':results,'capture':str(a.freeze),'capture_inputs':len(b),'reader_sha256':h(a.readers),'analysis_delta':['-eva-min-loop-unroll','4'],'scope':'One extra fixed-budget comparison of two final-source contexts; no proof aggregation or historical status replacement.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n')
