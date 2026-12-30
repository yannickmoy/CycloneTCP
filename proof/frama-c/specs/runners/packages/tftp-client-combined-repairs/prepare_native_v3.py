"""Build source-exact combined native views; retain historical controls/oracles."""
from pathlib import Path
import argparse,json,hashlib,shutil,sys
p=argparse.ArgumentParser();p.add_argument('--combined',required=True,type=Path);p.add_argument('--open-fix-assets',required=True,type=Path);p.add_argument('--io-repair',required=True,type=Path);p.add_argument('--out',required=True,type=Path);z=p.parse_args();R=Path.cwd();O=z.out.resolve();assert not O.exists();O.mkdir();C=z.combined.resolve();P=Path(__file__).resolve().parent;H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();sys.path.insert(0,str(R/'proof/frama-c/specs/runners/packages/tftp-client-open'));from source_span import function_span
s=(C/'forward/tftp/tftp_client.c').read_text();audit=[]
def body(text,n):
 a,b=function_span(text,n);return ''.join(text.splitlines(True)[a-1:b])
def replace(text,n,new):
 try:old=body(text,n)
 except AssertionError:return text+'\n'+new+'\n'
 assert text.count(old)==1;return text.replace(old,new,1)
A=O/'open-assets';shutil.copytree(z.open_fix_assets.resolve(),A)
for suf in ['.c','-unit.c']:
 f=A/'candidate'/('tftp/tftp_client'+suf);old=f.read_text();new=old
 for n in ['tftpClientOpenFile','tftpClientReadFile']:new=replace(new,n,body(s,n))
 f.write_text(new)
S=O/'io-repair';shutil.copytree(z.io_repair.resolve(),S)
for name in ['repaired.c','repaired-unit.c']:
 f=S/name;text=f.read_text()
 for n in ['tftpClientOpenFile','tftpClientReadFile']:text=replace(text,n,body(s,n))
 f.write_text(text)
pr=json.loads((S/'preparation.json').read_text());pr['combined_source']=str(C/'forward/tftp/tftp_client.c');pr['combined_source_sha256']=H(C/'forward/tftp/tftp_client.c');pr['files']={f.name:H(f)for f in S.iterdir()if f.is_file()and f.name!='preparation.json'};(S/'preparation.json').write_text(json.dumps(pr,indent=2)+'\n')
T=O/'transient';T.mkdir();shutil.copy2(P/'transient.c',T/'native.c');shutil.copy2(A/'selection.json',T/'selection.json');M=json.loads((A/'source-lineage.json').read_text());units=M['units'].copy();extra={'core/socket.c':['socketSendTo'],'core/udp.c':['udpSendDatagram','udpSendBuffer','udpAllocBuffer'],'core/net.c':['netGetDefaultInterface'],'tftp/tftp_client_misc.c':['tftpClientRetransmitPacket'],'Common/os_port_none.c':['osAllocMem','osFreeMem'],'Common/cpu_endian.c':['swapInt32']};new_units={'core/ip.c':(['ipIsMulticastAddr','ipAllocBuffer'],'ipSendDatagram'),'core/ethernet.c':(['ethAllocBuffer'],'ethInit')}
for view in ['original','candidate']:
 shutil.copytree(A/view,T/view)
 for rel,names in extra.items():
  src=(R.parent if rel.startswith('Common/')else R)/rel;full=src.read_text();dest=T/view/rel.replace('.c','-unit.c');text=dest.read_text()
  # Existing NoRTOS extracted unit ends with the original enclosing #endif.
  tail='' # Existing open package extracts balanced noRTOS bodies without outer guard.
  if tail:assert text.rstrip().endswith('#endif');at=text.rfind('#endif');text=text[:at]
  for n in names:
   assert n not in [x.get('function')for x in audit if x.get('view')==view and x.get('rel')==rel];text+='\n'+body(full,n)+'\n';audit.append({'view':view,'rel':rel,'function':n,'source':str(src),'source_sha256':H(src),'body_sha256':hashlib.sha256(body(full,n).encode()).hexdigest(),'instrumentation':'none'})
  dest.write_text(text+tail)
 for rel,(names,first)in new_units.items():
  src=R/rel;full=src.read_text();a,b=function_span(full,first);text=''.join(full.splitlines(True)[:a-1])
  for n in names:text+='\n'+body(full,n)+'\n';audit.append({'view':view,'rel':rel,'function':n,'source':str(src),'source_sha256':H(src),'body_sha256':hashlib.sha256(body(full,n).encode()).hexdigest(),'instrumentation':'none'})
  if rel=='core/ethernet.c':text+='\n#endif\n'
  dest=T/view/rel.replace('.c','-unit.c');dest.write_text(text);shutil.copy2(src,T/view/rel);shutil.copy2(src.with_suffix('.h'),(T/view/rel).with_suffix('.h'))
 for rel in ['core/net_mem.c','core/net_mem.h']:shutil.copy2(R/rel,T/view/rel)
# Remove only explicitly replaced abort boundaries. New absent paths stay abort-only.
b=(A/'backends.c').read_text();b=b.replace('const IpAddr IP_ADDR_UNSPECIFIED = {0};','')
for n in ['netBufferFree','netBufferRead','socketSendTo','tftpClientRetransmitPacket']:
 old=body(b,n);b=b.replace(old,'',1)
b+='\n#include "ipv4/ipv4_misc.h"\n#include "ipv6/ipv6_misc.h"\n#include "core/udp.h"\n'
exclusions={'core/tcp.c':['tcpSend'],'core/raw_socket.c':['rawSocketSendIpPacket','rawSocketSendEthPacket'],'ipv4/ipv4_misc.c':['ipv4SelectSourceAddr'],'ipv6/ipv6_misc.c':['ipv6SelectSourceAddr'],'core/ip.c':['ipCalcUpperLayerChecksumEx','ipSendDatagram'],'core/udp.c':['udpDumpHeader']}
for rel,names in exclusions.items():
 full=(R/rel).read_text()
 for n in names:
  old=body(full,n);sig=old[:old.index('{')];b+='\n'+sig+'{ abort(); }\n'
(T/'backends.c').write_text(b);units+=['core/ip.c','core/ethernet.c','core/net_mem.c'];M['units']=units;M['native_additions']=audit;M['exclusions']=exclusions;(T/'source-lineage.json').write_text(json.dumps(M,indent=2)+'\n');(O/'preparation.json').write_text(json.dumps({'argv':[sys.executable,*sys.argv],'combined_sha256':H(C/'forward/tftp/tftp_client.c'),'units':units,'actual_helpers':audit,'fault_injection':'Only malloc failure injection, else actual libc malloc; no successful network/backend replacement. No executable instrumentation in target/helper bodies.','files':{str(f.relative_to(O)):H(f)for f in O.rglob('*')if f.is_file()},'reviewed':False,'accepted':False,'certified':False},indent=2)+'\n');print(H(O/'preparation.json'))
