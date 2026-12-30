"""Publish a fresh worker candidate binding after original-body import consumption checks."""
from pathlib import Path
import argparse,hashlib,json,os

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--contract',type=Path,required=True);p.add_argument('--canonical-audit',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();c=json.loads(a.canonical_audit.read_text());assert c['candidate_override']['function']=='dnsSdResponderSendGoodbye';assert c['candidate_override']['sha256']==h(a.contract)
 for b in c['bindings']:assert h(b['source'])==b['source_sha256'] and h(b['template'])==b['template_sha256']
 record={'revision':'send-goodbye-prefix-result-set-v1','identity':'dns_sd/dns_sd_responder_misc.c:dnsSdResponderSendGoodbye:1','active_template':a.contract.name,'active_sha256':h(a.contract),'target_source_sha256':h(a.root/'dns_sd/dns_sd_responder_misc.c'),'canonical_binding_report':str(a.canonical_audit.resolve()),'canonical_binding_report_sha256':h(a.canonical_audit),'timing':'Published before substantive target execution, after source/template/site resolution and effective imported-view equality.','consumer_identities':c['affected_ordinary_consumers'],'helpers':'Original canonical C/H/body interfaces unchanged and not assumed proved. Previous incomplete source-bound independent attempts are references only; actual bodies retained for fresh finite Eva/From.','publication':'Worker package candidate; coordinator owns shared catalog publication/consumer invalidation.','reviewed':False,'accepted':False,'certified':False}
 a.out.parent.mkdir(parents=True,exist_ok=True)
 with a.out.open('x') as f:json.dump(record,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
if __name__=='__main__':main()
