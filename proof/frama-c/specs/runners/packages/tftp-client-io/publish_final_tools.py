"""Publish unchanged reviewed draft bytes only after final analyzer capture closes."""
from pathlib import Path
import json,shutil,hashlib,ast,difflib
R=Path.cwd();A=R.parent/'tmp/tftp-client-io';D=R.parent/'tmp/tftp-client-io-drafts';P=R/'proof/frama-c/specs/runners/packages/tftp-client-io';F=R/'fixes/tftp-read-file-counter-alias';J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert J(A/'final-sequence-01/status.json')['exit']==0;assert J(A/'final-wp-01-runtime/freeze.json')['unchanged'];assert J(A/'final-wp-01-runtime/status.json')['exit']==0
mapping={'validate_final.py':D/'validate_final_checked.py','native_checks_final.py':D/'native_checks_final.py','audit_tests.py':D/'audit_tests_v4.py','render.py':D/'render_v6.py','seal.py':D/'seal_v2.py','README.md':D/'README_v3.md','prepare_counter_repair_checked.py':D/'prepare_counter_repair_checked.py','counter-alias-witness.c':F/'counter-alias-witness.c','counter-alias-regression.c':F/'counter-alias-regression.c'};rows={}
for name,source in mapping.items():
 target=P/name;assert not target.exists(),target
 if source.suffix=='.py':ast.parse(source.read_text())
 shutil.copy2(source,target);assert H(source)==H(target);rows[name]={'source':str(source),'target':str(target),'sha256':H(target)}
(P/'final-tool-publication.json').write_text(json.dumps({'copies':rows,'qualification':'New reusable locations for unchanged pinned drafts/fixtures after all substantive captures. Historical tools and drafts retained; no analysis retry.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(rows)
