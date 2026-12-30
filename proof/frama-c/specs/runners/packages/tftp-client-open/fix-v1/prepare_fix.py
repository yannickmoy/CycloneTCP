import pathlib,json,hashlib,sys,shutil,argparse,re
sys.dont_write_bytecode=True
R=pathlib.Path.cwd();P=pathlib.Path(__file__).resolve().parent;sys.path.insert(0,str(P.parent));from source_span import function_span
p=argparse.ArgumentParser();p.add_argument('--assets',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);z=p.parse_args();A=z.assets.resolve();O=z.out.resolve();assert not O.exists();shutil.copytree(A,O)
H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert (A/'original/tftp/tftp_client.c').read_bytes()==(P/'tftp_client.original.c').read_bytes()
repaired=(P/'tftp_client.repaired.c').read_text();(O/'candidate/tftp/tftp_client.c').write_text(repaired)
# Build source-exact selected unit from repaired full source, retaining original actual prefix.
s=(A/'original/tftp/tftp_client-unit.c').read_text();lo,hi=function_span(s,'tftpClientOpenFile');nl,nh=function_span(repaired,'tftpClientOpenFile');lines=s.splitlines(keepends=True);body=''.join(repaired.splitlines(keepends=True)[nl-1:nh]);s=''.join(lines[:lo-1])+body+''.join(lines[hi:]);(O/'candidate/tftp/tftp_client-unit.c').write_text(s)
# Other candidate bytes revert to original annotations; this repair is executable-only.
for f in (O/'original').rglob('*'):
 if f.is_file() and f.relative_to(O/'original').as_posix() not in ['tftp/tftp_client.c','tftp/tftp_client-unit.c']:
  shutil.copy2(f,O/'candidate'/f.relative_to(O/'original'))
native=(A/'native.c').read_text()
a='error_t actual=tftpClientOpenFile(&c,filename,mode);CHECK(actual==ERROR_WOULD_BLOCK);CHECK(c.state==((mode&TFTP_FILE_MODE_WRITE)?TFTP_CLIENT_STATE_WRQ:TFTP_CLIENT_STATE_RRQ));CHECK(c.block==((mode&TFTP_FILE_MODE_WRITE)?0:1));CHECK(c.socket==&n.socketTable[0]);CHECK(c.outPacketLen==0&&c.timestamp==0&&c.retransmitCount==0);CHECK(c.inPacketLen==0);CHECK(c.socket->eventMask==SOCKET_EVENT_RX_READY);CHECK(c.socket->event==FALSE);CHECK(systemTicks==0);'
b='''error_t actual=tftpClientOpenFile(&c,filename,mode);
#ifdef EXPECT_FIXED
  CHECK(actual==ERROR_INVALID_PARAMETER);CHECK(c.state==TFTP_CLIENT_STATE_CLOSED);CHECK(c.socket==NULL);CHECK(!memcmp(&c,&ce,sizeof c));CHECK(n.socketTable[0].type==SOCKET_TYPE_UNUSED);CHECK(n.socketTable[0].eventMask==0);
#else
  CHECK(actual==ERROR_WOULD_BLOCK);CHECK(c.state==((mode&TFTP_FILE_MODE_WRITE)?TFTP_CLIENT_STATE_WRQ:TFTP_CLIENT_STATE_RRQ));CHECK(c.block==((mode&TFTP_FILE_MODE_WRITE)?0:1));CHECK(c.socket==&n.socketTable[0]);CHECK(c.outPacketLen==0&&c.timestamp==0&&c.retransmitCount==0);CHECK(c.inPacketLen==0);CHECK(c.socket->eventMask==SOCKET_EVENT_RX_READY);CHECK(c.socket->event==FALSE);
#endif
  CHECK(systemTicks==0);'''
assert native.count(a)==1;native=native.replace(a,b);(O/'native.c').write_text(native)
M=json.loads((O/'source-lineage.json').read_text());M['repair']={'full_original':str(P/'tftp_client.original.c'),'full_repaired':str(P/'tftp_client.repaired.c'),'original_sha256':H(P/'tftp_client.original.c'),'repaired_sha256':H(P/'tftp_client.repaired.c'),'source_changes':['Four request-helper return assignments','Two error cleanup/closed-state branches before existing block/state advancement'],'not_formal_revalidation':True};(O/'source-lineage.json').write_text(json.dumps(M,indent=2)+'\n')
(O/'repair-inputs.json').write_text(json.dumps({str(f):H(f) for f in O.rglob('*') if f.is_file()},indent=2)+'\n');print(O)
