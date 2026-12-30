"""Validate all three dependency behaviors at distinct, nonmerged call sites."""
import argparse,pathlib,json,csv,shlex,sys,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();fn='dhcpServerIsIpAddrInPool';profile=run/'dhcp__dhcp_server_misc.c';base=profile/fn;entry=w/'entry.c';entry.write_text(r'''
#include "dhcp/dhcp_server_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1,"Reviewed host-address table");
void proofEvaGeneratedEntry(void) {
 DhcpServerContext inside,below,above;NetInterface iface,unwritten;bool_t result;
 inside.interface=&iface;inside.ipAddrRangeMin=HTONL(0);inside.ipAddrRangeMax=HTONL(UINT32_MAX);iface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;
 Ipv4Addr query=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=dhcpServerIsIpAddrInPool(&inside,query);
 /*@ assert full_range_inside: result==TRUE; */
 /*@ assert inactive_address_unwritten: !\initialized(&iface.ipv4Context.addrList[0].addr); */
 iface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_VALID;iface.ipv4Context.addrList[0].addr=HTONL(0x10203040U);
 result=dhcpServerIsIpAddrInPool(&inside,HTONL(0x10203040U));
 /*@ assert assigned_host_rejected: result==FALSE; */
 iface.ipv4Context.addrList[0].addr=HTONL(0x10203041U);
 result=dhcpServerIsIpAddrInPool(&inside,HTONL(0x10203040U));
 /*@ assert different_host_accepted: result==TRUE; */
 below.interface=&unwritten+1;below.ipAddrRangeMin=HTONL(1);
 result=dhcpServerIsIpAddrInPool(&below,HTONL(0));
 /*@ assert below_minimum: result==FALSE; */
 /*@ assert maximum_unwritten: !\initialized(&below.ipAddrRangeMax); */
 above.interface=NULL;above.ipAddrRangeMin=HTONL(0);above.ipAddrRangeMax=HTONL(0);
 result=dhcpServerIsIpAddrInPool(&above,HTONL(UINT32_MAX));
 /*@ assert above_maximum: result==FALSE; */
 /*@ assert interface_unwritten: !\initialized(&unwritten.id); */
}
''');src=base/'eva'/fn/'command.txt';wp=base/'command.txt';builtins=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/__fc_builtin.h');s=builtins.read_text();assert re.search(r'extern unsigned long long Frama_C_unsigned_long_long_interval\(\s*unsigned long long min, unsigned long long max\)',s);native=w/'native-entry.c';native.write_text(entry.read_text().replace('#include <__fc_builtin.h>','extern unsigned long long Frama_C_unsigned_long_long_interval(unsigned long long,unsigned long long);'));extra={src,wp,entry,builtins,native,run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
a=shlex.split(src.read_text());old=base/'eva'/fn/'entry.c';idx=next(i for i,x in enumerate(a) if pathlib.Path(x).resolve()==old.resolve());a[idx]=str(entry);a[a.index('-report-csv')+1]=str(w/'eva-properties.csv');a[a.index('-save')+1]=str(w/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=shlex.split(wp.read_text());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');names=[fn,'swapInt32','proofEvaGeneratedEntry'];c[c.index('-wp-fct')+1]=','.join(names);c[c.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';c[c.index('-wp-script')+1]='init';c[c.index('-wp-strategy')+1]='Memory';c[c.index('-wp-report-json')+1]=str(w/'report.json');c[c.index('-wp-session')+1]=str(w/'session');c+=['-then','-report','-report-csv',str(w/'properties.csv')];v.command_run(a+['-then']+c,w)
a=shlex.split((profile/'native-command.txt').read_text());a[-1]=str(native);a[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];v.command_run(a,w,'native');rows=[x for x in csv.DictReader((w/'properties.csv').open(),delimiter='\t') if x['function'] in names];ds=[x for x in rows if x['function']==fn and x['property kind']=='from clause'];g=json.load((w/'report.json').open());after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);v.write_json(w/'result.json',{'inputs_unchanged':before==after,'goals':g,'properties':rows,'dependencies':ds,'scope':'Full query range in the inactive-host always-inside case, fixed matching/differing host addresses and fixed below/above queries with NULL/one-past interface and an unwritten maximum. Supplements the original full-range merged controls, whose below/above From clauses remain Unknown.'});print('goals',len(g),sum(x['passed'] for x in g),'properties',len(rows),'dependencies',[x['status'] for x in ds]);assert before==after and len(ds)==3 and all(x['status']=='Valid' for x in ds);assert g and all(x['passed'] for x in g);assert rows and all(x['status']=='Valid' for x in rows)
