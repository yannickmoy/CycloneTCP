"""Combine the two exact delivered patches and rematerialize existing final views."""
import argparse,pathlib,json,hashlib,shutil,subprocess,sys,difflib
p=argparse.ArgumentParser();p.add_argument('--open-assets',required=True,type=pathlib.Path);p.add_argument('--io-assets',required=True,type=pathlib.Path);p.add_argument('--main',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);z=p.parse_args();R=pathlib.Path.cwd();O=z.out.resolve();assert not O.exists();O.mkdir();H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();P=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(R/'proof/frama-c/specs/runners/packages/tftp-client-open'));from source_span import function_span
main=z.main.resolve();original=(main/'tftp/tftp_client.c').read_text();assert H(main/'tftp/tftp_client.c')=='fab6ff000aebc0e34a3f65c97f987075d74dfd41a65072a0c2b4aa68bbedd971';patches=[R/'fixes'/x/'repair.patch'for x in ['tftp-open-file-send-error','tftp-read-file-counter-alias']]
for tag,order in [('forward',patches),('reverse',patches[::-1])]:
 d=O/tag;(d/'tftp').mkdir(parents=True);(d/'tftp/tftp_client.c').write_text(original)
 for i,f in enumerate(order):
  argv=['patch','--batch','--fuzz=0','-p1','-d',str(d),'-i',str(f)];q=subprocess.run(argv,text=True,capture_output=True);(O/f'{tag}-{i}.json').write_text(json.dumps({'argv':argv,'exit':q.returncode,'stdout':q.stdout,'stderr':q.stderr},indent=2)+'\n');assert q.returncode==0
assert (O/'forward/tftp/tftp_client.c').read_bytes()==(O/'reverse/tftp/tftp_client.c').read_bytes();combined=(O/'forward/tftp/tftp_client.c').read_text();assert H(O/'forward/tftp/tftp_client.c')=='eadf3d8281896f76ca82ae571af73edff67f79051979f2ceb925ab3e2e68e5e5';(O/'combined.patch').write_text(''.join(difflib.unified_diff(original.splitlines(True),combined.splitlines(True),fromfile='a/tftp/tftp_client.c',tofile='b/tftp/tftp_client.c')))
def body(s,n):
 a,b=function_span(s,n);return ''.join(s.splitlines(True)[a-1:b])
def replace(s,n,new):
 try:old=body(s,n)
 except AssertionError:return s+'\n'+new+'\n'
 assert s.count(old)==1;return s.replace(old,new,1)
audit=[]
for slug,src in [('open',z.open_assets.resolve()),('io',z.io_assets.resolve())]:
 dst=O/(slug+'-assets');shutil.copytree(src,dst)
 for view in ['original','candidate','false']:
  for suffix in ['.c','-unit.c']:
   f=dst/view/('tftp/tftp_client'+suffix);old=f.read_text();new=old
   for n in ['tftpClientOpenFile','tftpClientReadFile']:new=replace(new,n,body(combined,n))
   f.write_text(new);audit.append({'path':str(f),'before_sha256':hashlib.sha256(old.encode()).hexdigest(),'after_sha256':H(f),'changed_bodies':['tftpClientOpenFile','tftpClientReadFile'],'both_bodies_exact':all(body(new,n)==body(combined,n)for n in ['tftpClientOpenFile','tftpClientReadFile'])})
 m=json.loads((dst/'source-lineage.json').read_text());m['combined_repair']={'current_main_sha256':H(main/'tftp/tftp_client.c'),'combined_sha256':H(O/'forward/tftp/tftp_client.c'),'patches':{str(f):H(f)for f in patches},'existing_candidate_clauses_unchanged':True,'qualification':'Body changes only in fresh views; previous interface/helper results are not transferred as certificates.'};(dst/'source-lineage.json').write_text(json.dumps(m,indent=2)+'\n')
(O/'body-replacement-audit.json').write_text(json.dumps(audit,indent=2)+'\n');(O/'preparation.json').write_text(json.dumps({'argv':[sys.executable,*sys.argv],'cwd':str(R),'main_source':str(main/'tftp/tftp_client.c'),'main_sha256':H(main/'tftp/tftp_client.c'),'combined_sha256':H(O/'forward/tftp/tftp_client.c'),'combined_patch_sha256':H(O/'combined.patch'),'patches':{str(f):H(f)for f in patches},'commute':True,'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(H(O/'preparation.json'))
