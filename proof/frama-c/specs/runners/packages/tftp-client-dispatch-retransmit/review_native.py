import pathlib,json,hashlib,argparse
from native_checks import validate_native
p=argparse.ArgumentParser();p.add_argument('--phase',type=pathlib.Path,required=True);p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();N=z.phase.resolve();A=z.assets.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();J=lambda p:json.loads(p.read_text());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert J(N/'status.json')['inputs_unchanged'];assert J(N/'inputs-before.json')==J(N/'inputs-after.json')
assert J(N.with_name(N.name+'-sdk')/'status.json')['inputs_unchanged']
assert J(N.with_name(N.name+'-runtime')/'freeze.json')['unchanged']
result=validate_native(N,None,None,A,J(N/'commands.json'),H,J)
(O/'summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
