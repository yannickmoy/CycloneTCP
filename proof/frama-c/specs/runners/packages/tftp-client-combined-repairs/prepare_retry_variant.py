"""Successor to historical all-error cleanup: preserve formatted-packet retry."""
from pathlib import Path
import argparse,json,hashlib,sys,shutil,difflib
p=argparse.ArgumentParser();p.add_argument('--combined',required=True,type=Path);p.add_argument('--out',required=True,type=Path);z=p.parse_args();R=Path.cwd();A=z.combined.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();sys.path.insert(0,str(R/'proof/frama-c/specs/runners/packages/tftp-client-open'));from source_span import function_span
s=(A/'forward/tftp/tftp_client.c').read_text();original=(R/'tftp/tftp_client.c').read_text();assert H(A/'forward/tftp/tftp_client.c')=='eadf3d8281896f76ca82ae571af73edff67f79051979f2ceb925ab3e2e68e5e5'
def body(t,n):
 a,b=function_span(t,n);return ''.join(t.splitlines(True)[a-1:b])
old=body(s,'tftpClientOpenFile');new=old.replace('//Do not advance the transfer after a rejected request\n               if(error)','//A rejected request has no formatted packet to retransmit\n               if(error == ERROR_INVALID_PARAMETER)');assert new.count('if(error == ERROR_INVALID_PARAMETER)')==2
needle='''               //Initialize block number''';replacement='''               //Other send failures are handled by the retransmission logic
               error = NO_ERROR;

               //Initialize block number''';assert new.count(needle)==2;new=new.replace(needle,replacement);assert new!=old;combined=s.replace(old,new,1);assert body(combined,'tftpClientReadFile')==body(s,'tftpClientReadFile')
(O/'forward/tftp').mkdir(parents=True);(O/'forward/tftp/tftp_client.c').write_text(combined);(O/'original.c').write_text(original);open_only=original.replace(body(original,'tftpClientOpenFile'),new,1);(O/'open-only.c').write_text(open_only)
for name,t in [('open-file-retry.patch',open_only),('combined.patch',combined)]:
 (O/name).write_text(''.join(difflib.unified_diff(original.splitlines(True),t.splitlines(True),fromfile='a/tftp/tftp_client.c',tofile='b/tftp/tftp_client.c')))
(O/'successor-from-all-error.diff').write_text(''.join(difflib.unified_diff(s.splitlines(True),combined.splitlines(True),fromfile='all-error-combined.c',tofile='retry-preserving-combined.c')))
for slug in ['open','io']:
 dst=O/(slug+'-assets');shutil.copytree(A/(slug+'-assets'),dst)
 for view in ['original','candidate','false']:
  for suffix in ['.c','-unit.c']:
   f=dst/view/('tftp/tftp_client'+suffix);t=f.read_text();before=body(t,'tftpClientOpenFile');f.write_text(t.replace(before,new,1));assert body(f.read_text(),'tftpClientReadFile')==body(combined,'tftpClientReadFile')
 m=json.loads((dst/'source-lineage.json').read_text());m['combined_repair']['successor']={'combined_sha256':H(O/'forward/tftp/tftp_client.c'),'open_patch_sha256':H(O/'open-file-retry.patch'),'reason':'ERROR_INVALID_PARAMETER returns before request construction in actual RRQ/WRQ helpers. Other send errors retain original timed retransmission using formatted packet; all-error cleanup proposal historical only.','clauses_changed':False};(dst/'source-lineage.json').write_text(json.dumps(m,indent=2)+'\n')
(O/'preparation.json').write_text(json.dumps({'argv':[sys.executable,*sys.argv],'main_original_sha256':hashlib.sha256(original.encode()).hexdigest(),'previous_combined_sha256':H(A/'forward/tftp/tftp_client.c'),'combined_sha256':H(O/'forward/tftp/tftp_client.c'),'open_patch_sha256':H(O/'open-file-retry.patch'),'combined_patch_sha256':H(O/'combined.patch'),'read_patch_unchanged':True,'qualification':'Any ERROR_INVALID_PARAMETER from the helper takes cleanup; other return codes preserve pre-repair handling. No claim of successful send or network service. Actual allocator failure and subsequent retry tested separately.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(H(O/'preparation.json'))
