from pathlib import Path
import argparse,json,hashlib,sys,re
p=argparse.ArgumentParser();p.add_argument('--phase',type=Path,required=True);p.add_argument('--tools',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();P=a.phase.resolve();O=a.out.resolve();O.mkdir();sys.path.insert(0,str(a.tools.resolve()));from csv_properties import read_report
J=lambda f:json.loads(f.read_text());H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();assert J(P/'status.json')['inputs_unchanged'];rows={}
for c in J(P/'commands.json'):
 n=c['name'];f=P/(n.removesuffix('-eva')+'-eva.csv');
 if not f.exists():
  rows[n]={'completed':False,'exit':c['exit'],'timeout':c['timeout'],'from_rows':[],'qualification':'Missing export; nonpositive.'};continue
 table,meta=read_report(f);selected=[r for r in table if r['function']in ['ipCompAddr','tftpClientProcessPacket','tftpClientRetransmitPacket','tftpClientProcessEvents','tftpClientProcessDataPacket','tftpClientProcessAckPacket','tftpClientProcessErrorPacket','socketReceiveFrom','socketSendTo','udpReceiveDatagram','osResetEvent','osWaitForEvent']and r['property kind']=='from clause'];text=(P/n/'command.log').read_text();lines=text.splitlines();messages=['\n'.join(lines[max(0,i-2):i+8])for i,s in enumerate(lines)if 'cannot validate indirect dependencies'in s];rows[n]={'completed':c['exit']==0 and not c['timeout'],'exit':c['exit'],'timeout':c['timeout'],'csv_sha256':H(f),'csv_rows':meta['rows'],'from_rows':selected,'indirect_diagnostics':messages,'log_sha256':H(P/n/'command.log')}
(O/'summary.json').write_text(json.dumps({'entries':rows,'qualification':'Read-only exact From rows/diagnostics from the closed assessment; no clause changes or proof retry.','reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print({n:[(r['status'],r['property'])for r in x['from_rows']if r['status']!='Valid']for n,x in rows.items()})
