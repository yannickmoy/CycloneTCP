"""Read-only qualification of recorded map pins versus actual closed before/after inputs."""
from pathlib import Path
import argparse,hashlib,json

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--map',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--launcher',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();m=json.loads(a.map.read_text());before=json.loads((a.capture/'inputs-before.json').read_text());assert before==json.loads((a.capture/'inputs-after.json').read_text());assert json.loads((a.capture/'freeze.json').read_text())['unchanged'];assert before[str(a.map.resolve())]==h(a.map);pins=m['pins'];assert pins
 for name,digest in pins.items():assert before[str(Path(name).resolve())]==digest==h(name),name
 source=a.launcher.read_text();assert "for field in ['assets_sha256','prior_inputs']:"in source and "m.get(field,{})"in source
 result={'map':str(a.map),'map_sha256':h(a.map),'capture':str(a.capture),'before_sha256':h(a.capture/'inputs-before.json'),'after_sha256':h(a.capture/'inputs-after.json'),'recorded_pins':len(pins),'all_pins_match_actual_before_after_and_current':True,'launcher':str(a.launcher),'launcher_sha256':h(a.launcher),'qualification':'This historical launcher validates assets_sha256/prior_inputs, not the differently named pins field. Those pins were recorded metadata, not an automatic prelaunch gate. Actual contemporaneous before/after manifests contain the exact expected bytes; this read-only check independently establishes their match after execution. No historical gate or coverage is invented; no analyzer rerun. Future copied launcher supports all three field names.','reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'matched_pins':len(pins),'historical_prelaunch_pins_guard':False}))
if __name__=='__main__':main()
