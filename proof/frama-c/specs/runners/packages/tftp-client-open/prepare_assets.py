from pathlib import Path
import shutil,json,hashlib,difflib
R=Path.cwd();D=R.parent/'tmp/tftp-client-open-drafts';old=R/'proof/frama-c/specs/runners/packages/tftp-client-finalizers'
s=(D/'materialize.py').read_text().replace("(['tftpClientOpenFile']","(['tftpClientInit','tftpClientBindToInterface','tftpClientOpenFile']").replace("(['netLock','netUnlock']","(['netLock','netUnlock','netGetDefaultContext']").replace("'socketClose']","'socketClose','socketReceiveFrom']").replace("'udpIsPortInUse']","'udpIsPortInUse','udpReceiveDatagram','udpUpdateEvents']").replace("'osGetSystemTime']","'osGetSystemTime','osSetEvent','osResetEvent','osWaitForEvent']").replace(" 'Common/os_port_none.c':"," 'Common/cpu_endian.c':(['swapInt16'],'swapInt16'),\n 'Common/os_port_none.c':")
(D/'materialize.py').write_text(s)
for name in ['run_setup_native.py','run_imported.py','prepare_import.py']:
 s=(old/name).read_text().replace('tftpClientDeinit/command.txt','tftpClientOpenFile/command.txt').replace('len(names)==7','len(names)==6').replace('len(selected)==7','len(selected)==6').replace('len(actual)==7','len(actual)==6').replace('Resolve seven','Resolve six')
 if name!='prepare_import.py':
  start=s.index('F=[');end=s.index('def wp(',start)
  s=s[:start]+'''F=['proofOpenAvailable','proofOpenFull','proofFileAbsent','proofFileNullName','proofFileReadReady','proofFileWriteReady','proofFileRejected','proofFileFull'];scopes={f:['tftpClientOpenConnection','tftpClientCloseConnection'] if f.startswith('proofOpen') else ['tftpClientOpenFile','tftpClientOpenConnection','tftpClientCloseConnection'] for f in F}
'''+s[end:]
  s=s.replace("[('connection','tftpClientCloseConnection'),('locks','osAcquireMutex,osReleaseMutex,netLock,netUnlock'),('socket','socketClose')]","[('connection','tftpClientCloseConnection'),('locks','osAcquireMutex,osReleaseMutex,netLock,netUnlock'),('clock','osGetSystemTime'),('setters','socketSetInterface,socketSetTimeout'),('allocator','socketAllocate'),('open','socketOpenEx'),('ports','udpGetDynamicPort,udpIsPortInUse'),('tcp-fallback','tcpKillOldestConnection'),('receive','socketReceiveFrom,udpReceiveDatagram')]")
  s=s.replace('badDeinitStorage,badDeinitUninitialized,badFileStorage,badFileUninitialized,admittedDeinitSocket,admittedFileSocket','badOpenNull,badOpenUninitialized,badFileStorage,badFileUninitialized,admittedOpenSocket,admittedOpenNetwork,admittedFileSocket')
  s=s.replace("['deinit-invalid','deinit-readonly','file-invalid','file-readonly','deinit-socket','file-socket','deinit-network','file-network','false-clear','false-state']","['open-null','open-readonly','file-invalid','file-readonly','open-socket','file-socket','open-network','file-name','false-open','false-file']")
 if name=='run_setup_native.py':
  s=s.replace("return[str(A/view/f.replace('.c','-unit.c'))for f in M['units']if not(native and f=='core/net.c')]","return[str(A/view/(f if native and f=='core/net_misc.c' else f.replace('.c','-unit.c')))for f in M['units']if not(native and f=='core/net.c')]")
 (D/name).write_text(s)
 (D/(name+'.lineage.diff')).write_text(''.join(difflib.unified_diff((old/name).read_text().splitlines(True),s.splitlines(True),fromfile='predecessor/'+name,tofile='current/'+name)))
