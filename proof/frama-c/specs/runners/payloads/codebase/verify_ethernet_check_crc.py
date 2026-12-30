"""Investigate Ethernet CRC verification guards and actual software dependency."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['general','hardware'],default='general');p.add_argument('--implementation',choices=['modular','inlined'],default='modular');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);fn='ethCheckCrc';profile=run/'core__ethernet_misc.c';target=profile/fn;minimum='(sizeof(EthHeader)+ETH_CRC_SIZE)';large='length>='+minimum;software=large+' && !interface->nicDriver->autoCrcVerif';extent='(length<=UINT_MAX?length:(integer)UINT_MAX+1)'
lines=[' requires '+large+r' ==> \valid_read(&interface->nicDriver);',' requires '+large+r' ==> \initialized(&interface->nicDriver);',' requires '+large+r' ==> \object_pointer(interface->nicDriver);',' requires '+large+r' ==> \valid_read(&interface->nicDriver->autoCrcVerif);',' requires '+large+r' ==> \initialized(&interface->nicDriver->autoCrcVerif);']
if args.mode=='hardware':lines+=[' requires !('+software+');',r' terminates \true;']
else:lines+=[' requires '+software+r' ==> \valid_read(frame+(0 .. '+extent+'-1));',' requires '+software+r' ==> \initialized(frame+(0 .. '+extent+'-1));',' terminates length<'+minimum+' || interface->nicDriver->autoCrcVerif || length<=UINT_MAX;']
lines += [r' exits \false;',' behavior short_frame:','  assumes length<'+minimum+';',r'  assigns \result \from indirect:length;',r'  ensures \result==ERROR_INVALID_LENGTH;',' behavior hardware:','  assumes '+large+' && interface->nicDriver->autoCrcVerif;',r'  assigns \result \from indirect:length,indirect:interface,indirect:interface->nicDriver,indirect:interface->nicDriver->autoCrcVerif;',r'  ensures \result==NO_ERROR;']
if args.mode=='general':lines+=[' behavior software:','  assumes '+software+';',r'  assigns \result \from frame[0 .. '+extent+'-1],indirect:frame[0 .. '+extent+'-1],indirect:frame,indirect:length,indirect:interface,indirect:interface->nicDriver,indirect:interface->nicDriver->autoCrcVerif;',r'  ensures \result==NO_ERROR || \result==ERROR_WRONG_CHECKSUM;']
lines+=[' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
 old=(r/name).read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if name.endswith('.c') and args.mode=='hardware':s=s.replace('//The value of the residue is 0x2144DF1C',r'/*@ assert excluded_software: \false; */'+'\n      //The value of the residue is 0x2144DF1C')
 if args.implementation=='inlined':
  i=s.index('uint32_t ethCalcCrc(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"');(view/name).write_text(s)
checks={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/ethernet_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet_misc.c');new=subprocess.check_output(a);assert old==new;checks['core/ethernet_misc.c']={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define ETH_FAST_CRC_SUPPORT DISABLED' in macros
entry=w/'entry.c';body=r"""NetInterface interface;NicDriver driver;error_t result;
 size_t shortLength=Frama_C_interval(0,17);
 result=ethCheckCrc(NULL,NULL,shortLength);/*@ assert short_frame: result==ERROR_INVALID_LENGTH; */
 /*@ assert unused_short: !\initialized(&interface.nicDriver); */
 interface.nicDriver=&driver;driver.autoCrcVerif=Frama_C_interval(1,2147483647);
 if(driver.autoCrcVerif!=0){
  result=ethCheckCrc(&interface,NULL,18446744073709551615ULL);/*@ assert hardware_max: result==NO_ERROR; */
  result=ethCheckCrc(&interface,NULL,18);/*@ assert hardware_min: result==NO_ERROR; */
 }
 driver.autoCrcVerif=Frama_C_interval((-2147483647-1),-1);
 result=ethCheckCrc(&interface,NULL,18446744073709551615ULL);/*@ assert hardware_negative_max: result==NO_ERROR; */
 result=ethCheckCrc(&interface,NULL,18);/*@ assert hardware_negative_min: result==NO_ERROR; */
 /*@ assert unused_fields: !\initialized(&interface.netContext) && !\initialized(&driver.autoCrcCalc); */
"""
if args.mode=='general':
 import binascii
 crc=binascii.crc32(bytes(14));body+='driver.autoCrcVerif=0;uint8_t frame[18]={0};\n';body+='\n'.join('frame['+str(14+i)+']='+str((crc>>(8*i))&255)+';' for i in range(4));body+=r"""
 result=ethCheckCrc(&interface,frame,18);/*@ assert valid_frame: result==NO_ERROR; */
 frame[0]=1;
 result=ethCheckCrc(&interface,frame,18);/*@ assert corrupt_frame: result==ERROR_WRONG_CHECKSUM; */
 /*@ assert input_frame: frame[0]==1 && frame[1]==0; */
"""
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/ethernet_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet_misc.c')]=str(view/'core/ethernet_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-variant-with-terminates','-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-eva-slevel','400','-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];
if args.implementation=='inlined':
 a[a.index('-then'):a.index('-then')]=['-inline-calls','ethCalcCrc'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','ethCalcCrc']
extra={r/name for name in ['core/ethernet_misc.c','core/ethernet_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
