"""One proposed loop-only refinement; keep all function clauses/body tokens.
No execution here. Use only after inspecting/closing the initial assessment.
"""
from pathlib import Path
import argparse,json,shutil,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--initial',type=Path,required=True);p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();shutil.copytree(a.initial,a.out);scope=json.loads((a.initial/'scope.json').read_text());sizes=scope['profile_values']['measured_sizes'];m=json.loads((a.initial/'interfaces.json').read_text());edits=[]
def add(path,before,clauses):
 actual=a.root.parent/path;assert actual.read_text().count(before)==1,(path,before)
 at=before.rfind('for(');assert at>=0;line=before.rfind('\n',0,at)+1;indent=before[line:at];assert not indent.strip();after=before[:line]+indent+'/*@\n'+''.join(indent+'   '+v+'\n' for v in clauses)+indent+'*/\n'+before[line:]
 edits.append({'path':path,'before':before,'after':after,'reason':'Fresh loop bounds/frame/variant obligations; not an assumed lemma or body change'})
add('CycloneTCP/ipv6/ipv6.c','   //Find the longest run of zeros for "::" short-handing\n   for(i = 0; i < 8; i++)',[
 'loop invariant search_index: 0 <= i <= 8;',
 'loop invariant zero_bounds: 0 <= zeroRunStart <= zeroRunEnd <= 8;',
 'loop invariant zero_length: zeroRunEnd == 0 || zeroRunEnd - zeroRunStart > 1;',
 'loop assigns i, j, zeroRunStart, zeroRunEnd;',
 'loop variant 8 - i;'])
add('CycloneTCP/ipv6/ipv6.c','      //Compute the length of the current sequence of zeroes\n      for(j = i; j < 8 && !ipAddr->w[j]; j++)',[
 'loop invariant run_index: i <= j <= 8;',
 'loop assigns j;',
 'loop variant 8 - j;'])
add('CycloneTCP/ipv6/ipv6.c','   //Format IPv6 address\n   for(p = str, i = 0; i < 8; i++)',[
 'loop invariant format_index: 0 <= i <= 8;',
 'loop invariant format_zero_bounds: 0 <= zeroRunStart <= zeroRunEnd <= 8;',
 'loop invariant format_zero_length: zeroRunEnd == 0 || zeroRunEnd - zeroRunStart > 1;',
 'loop variant 8 - i;'])
for comment,first,macro in [('Global addresses',1,'IPV6_ADDR_LIST_SIZE'),('IPv6 prefixes',0,'IPV6_PREFIX_LIST_SIZE'),('Default routers',0,'IPV6_ROUTER_LIST_SIZE'),('DNS servers',0,'IPV6_DNS_SERVER_LIST_SIZE')]:
 add('CycloneTCP/ipv6/slaac_misc.c','   //'+comment+'\n   for(i = '+str(first)+'; i < '+macro+'; i++)',[
 'loop invariant display_index: '+str(first)+' <= i <= '+str(sizes[macro])+';',
 'loop variant '+str(sizes[macro])+' - i;'])
assert len(edits)==7;m['annotation_edits']+=edits
# Relocate the unchanged external fixture reference, since this is a fresh sidecar package.
for row in m['extra_sources']:
 source=(a.initial/row['source']).resolve();row['source']=os.path.relpath(source,a.out)
(a.out/'interfaces.json').write_text(json.dumps(m,indent=2)+'\n')
scope['refinement']={'changes':'Only seven loop annotations: precise scalar frames for two read-only search loops; no bounded write frame for formatter/output loops. All original function clauses and input domains unchanged.','explicit_gaps':'No buffer-length/initialization bridge, successful sprintf result assumption, or logging/callback preservation. Loop invariants/variants/frames must be independently discharged; unresolved cuts keep consumers conditional.'};(a.out/'scope.json').write_text(json.dumps(scope,indent=2)+'\n')
for p in a.initial.glob('*.acsl.in'):assert p.read_bytes()==(a.out/p.name).read_bytes()
(a.out/'loop-refinement-map.json').write_text(json.dumps({'initial':str(a.initial.resolve()),'initial_manifest_sha256':hashlib.sha256((a.initial/'interfaces.json').read_bytes()).hexdigest(),'edits':edits,'function_clauses_equal':True,'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');os.sync()
