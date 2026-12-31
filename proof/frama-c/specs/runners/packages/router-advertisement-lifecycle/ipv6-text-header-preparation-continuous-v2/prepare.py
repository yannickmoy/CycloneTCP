"""Prospective actual formatter/header contracts; no generation before fresh profile."""
from pathlib import Path
import argparse,json,os,hashlib
p=argparse.ArgumentParser();p.add_argument('--profile',type=Path,required=True);p.add_argument('--entry',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();d=json.loads(a.profile.read_text());assert d['IPV6_TRACE_LEVEL']==5 and d['IPV6_SUPPORT']==1 and d['sizeof_ipv6_header']==40 and d['sizeof_ipv6_addr']==16 and d['linux_clock'] and d['sizeof_size_t']==8 and d['little_endian'] and not d['cpu_big_endian_macro'];a.out.mkdir();interfaces=[];edits=[]
contracts={'ipv6AddrToString':r'''   requires address_storage: \valid_read(ipAddr->w + (0..7));
   requires initialized_words: \initialized(ipAddr->w + (0..7));
   requires output_storage: str == \null || \valid(str + (0..39));
   terminates \true;
   exits \false;
   ensures selected_output: \old(str) != \null ==> \result == \old(str);
   ensures nonnull_output: \result != \null;
   // Actual sprintf/static-buffer effects unbounded. No initialized-string post.
''','ipv6DumpHeader':r'''   requires header_storage: \valid_read(ipHeader);
   requires initialized_header: \initialized(ipHeader);
   terminates \true;
   exits \false;
   // Explicit stronger whole packed header domain; real logger/formatter effects.
'''}
for name,body in contracts.items():
 (a.out/(name+'.acsl.in')).write_text('function '+name+':\n  contract:\n'+body);interfaces.append({'function':name,'template':name+'.acsl.in','sites':{'CycloneTCP/ipv6/ipv6.c':'replace' if name=='ipv6AddrToString' else 'remove','CycloneTCP/ipv6/ipv6.h':'remove'}})
 if name=='ipv6DumpHeader':
  needle='#endif\nvoid ipv6DumpHeader(const Ipv6Header *ipHeader)';edits.append({'path':'CycloneTCP/ipv6/ipv6.c','before':needle,'after':'#endif\n/*@\n'+body+'*/\nvoid ipv6DumpHeader(const Ipv6Header *ipHeader)','reason':'Enabled DEBUG contract outside disabled-trace guard; executable and directives unchanged.'})
loops=[('   //Find the longest run of zeros for "::" short-handing\n   for(i = 0; i < 8; i++)',r'''   //Find the longest run of zeros for "::" short-handing
   /*@
      loop invariant search_index: 0 <= i <= 8;
      loop invariant search_run: 0 <= zeroRunStart <= zeroRunEnd <= 8;
      loop assigns i, j, zeroRunStart, zeroRunEnd;
      loop variant 8-i;
   */
   for(i = 0; i < 8; i++)'''),('      //Compute the length of the current sequence of zeroes\n      for(j = i; j < 8 && !ipAddr->w[j]; j++)',r'''      //Compute the length of the current sequence of zeroes
      /*@
         loop invariant scan_index: i <= j <= 8;
         loop assigns j;
         loop variant 8-j;
      */
      for(j = i; j < 8 && !ipAddr->w[j]; j++)'''),('   //Format IPv6 address\n   for(p = str, i = 0; i < 8; i++)',r'''   //Format IPv6 address
   /*@
      loop invariant output_index: 0 <= i <= 8;
      loop invariant output_run: 0 <= zeroRunStart <= zeroRunEnd <= 8;
      loop variant 8-i;
   */
   for(p = str, i = 0; i < 8; i++)''')]
for before,after in loops:edits.append({'path':'CycloneTCP/ipv6/ipv6.c','before':before,'after':after,'reason':'Fresh requested index/termination obligations; no output-pointer/sprintf result bridge.'})
for name in ['osSuspendAllTasks','osResumeAllTasks']:
 (a.out/(name+'.acsl.in')).write_text('function '+name+':\n  contract:\n   terminates \\true;\n   exits \\false;\n   assigns \\nothing;\n');interfaces.append({'function':name,'template':name+'.acsl.in','sites':{'Common/os_port_none.c':'replace','Common/os_port_none.h':'remove'}})
(a.out/'interfaces.json').write_text(json.dumps({'interfaces':interfaces,'annotation_edits':edits,'extra_sources':[{'source':os.path.relpath(a.entry.resolve(),a.out),'destination':'CycloneTCP/proof/frama-c/codebase/contexts/ipv6-text-header-entry.c'}]},indent=2)+'\n')
(a.out/'scope.json').write_text(json.dumps({'reviewed':False,'accepted':False,'certified':False,'profile':d,'profile_sha256':hashlib.sha256(a.profile.read_bytes()).hexdigest(),'formatter':'Readable initialized eight words; nullable output selects actual static40-byte array, otherwise writable40-byte region. Aliases not excluded. No initialized-string, length, exact formatting, input-preservation or bounded global-effect post.','header':'Readable initialized whole packed40-byte header is explicit stronger domain, including bitfield byte representation; payload is unused. Disabled DEBUG profile is separate.','helpers':'Actual stdio/noRTOS/endian; original sprintf/fprintf interfaces retained, no successful formatter or initialization bridge.','loops':'Three actual loops with index/run bounds and variants; no assumed longest-run theorem or output p bound. Actual sprintf return arithmetic remains obligation.','ordinary_callers':'Header is actual formatter caller; packet-processing identities are not primary scope.'},indent=2)+'\n');os.sync()
