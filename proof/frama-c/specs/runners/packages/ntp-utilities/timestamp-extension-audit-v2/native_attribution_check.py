"""Read-only explicit spatial/null/false-observer checks against already audited raw controls."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--audit',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();r=json.loads(a.audit.read_text());observations=[]
assert len(r['controls'])==20
for x in r['controls']:
 mode=x['mode'];frame=x['first_target_or_fixture_frame'];line=frame['source_line'];path=Path(frame['source']);assert hashlib.sha256(path.read_bytes()).hexdigest()==frame['sha256']
 if mode in [1,3]:
  assert x['category'].startswith('UBSan: member access within null pointer')
  assert ('timestamp->seconds' if mode==1 else 'extension->fieldType') in line
  assert not x['reported_accesses'] and not x['allocation_geometry']
 elif mode in [2,4,5,6]:
  size,width,start={2:(1,4,0),4:(1,2,0),5:(4,1,4),6:(8,1,8)}[mode]
  assert x['category']=='heap-buffer-overflow'
  assert len(x['reported_accesses'])==1 and x['reported_accesses'][0]['operation']=='READ' and x['reported_accesses'][0]['width']==width
  assert len(x['allocation_geometry'])==1;region=x['allocation_geometry'][0];assert region['allocation_bytes']==size
  geo=region['access_geometry'];assert len(geo)==1 and geo[0]['start_offset']==start and geo[0]['end_offset_exclusive']==start+width and geo[0]['within_region'] is False
  addr=int(region['reported_address'],16);lo=int(region['region_start'],16);hi=int(region['region_end'],16)
  relation=region['relation'];distance=region['reported_distance'];assert {'after':addr-hi,'before':lo-addr,'inside of':addr-lo}[relation]==distance
  expected='timestamp->seconds' if mode==2 else 'extension->fieldType' if mode==4 else '*((const uint8_t *) data + i)'
  assert expected in line
 else:
  assert mode in [7,8,9,10] and x['category']=='deliberately-false-observer-assertion'
  marker={7:'FALSE_SHORT_OUTPUT',8:'FALSE_TIMESTAMP_BYTEORDER',9:'FALSE_ENCODED_LENGTH_EFFECT',10:'FALSE_INPUT_MUTATION'}[mode];assert marker in line
 observations.append({'name':x['name'],'mode':mode,'category':x['category'],'source':frame,'accesses':x['reported_accesses'],'geometry':x['allocation_geometry'],'matched_control_intent':True})
a.out.mkdir(parents=True);(a.out/'result.json').write_text(json.dumps({'audit_sha256':hashlib.sha256(a.audit.read_bytes()).hexdigest(),'controls':observations,'scope':'Actual source-bound diagnostic geometry and intended negative category only; no target theorem, validity-domain expansion, missing-width inference or rerun.'},indent=2)+'\n');print(json.dumps({'controls':len(observations)}))
