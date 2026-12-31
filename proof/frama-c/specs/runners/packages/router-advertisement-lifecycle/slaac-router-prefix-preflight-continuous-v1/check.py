from pathlib import Path
import argparse,json,hashlib,importlib.util,os
p=argparse.ArgumentParser();p.add_argument('--setup',type=Path,required=True);p.add_argument('--calibration',type=Path,required=True);p.add_argument('--prepared',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir();rp=Path(__file__).resolve().parent.parent
s=importlib.util.spec_from_file_location('adapter',rp/'original-body-adapter-continuous-v3/lane_importer.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);u=m.upstream()
assert json.loads((a.setup/'parse/analysis.status.json').read_text())=={'returncode':0}
assert json.loads((a.calibration/'parse/analysis.status.json').read_text())=={'returncode':0}
x=(a.setup/'parse/effective.c').read_text();y=(a.calibration/'parse/effective.c').read_text();assert u.c_tokens(x)==u.c_tokens(y)
selected=['swapInt32','osGetSystemTime','ipv6GetLinkLocalAddrState','ipv6CompPrefix','ndpGetOption','nicGetLogicalInterface','ipv6ChangeAddrState','slaacParsePrefixInfoOption','slaacParseRouterAdv']
rows=[]
for name in selected:
 xx=[z for z in u.extract(x) if z['function']==name and z['definition']];yy=[z for z in u.extract(y) if z['function']==name and z['definition']];assert len(xx)==len(yy)==1,name
 assert xx[0]['body']==yy[0]['body'],name
 rows.append({'function':name,'contract':xx[0]['body'],'sha256':hashlib.sha256(xx[0]['body'].encode()).hexdigest()})
prep=json.loads((a.prepared/'preparation.json').read_text());sourcepins={}
for rel,row in prep['copied_sources'].items():
 p=Path(row['source']);assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'];sourcepins[str(p)]=row['sha256']
(a.out/'binding.json').write_text(json.dumps({'contracts':rows,'setup_tokens_equal_calibration':True,'original_source_count':len(sourcepins),'original_sources':sourcepins,'representation':'original-body importer with private copied catalog overrides; no generated-C proof','library_scope':'Actual Linux noRTOS clock and endian source exception only; original libc models retained','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');os.sync()
