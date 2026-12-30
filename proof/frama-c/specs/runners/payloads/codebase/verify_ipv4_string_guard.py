"""Check IPv4 decimal parsing with Typed and the installed isdigit contract."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['word','bytes','guarded'],default='word');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);(view/'ipv4').mkdir();fn='ipv4StringToAddr';profile=run/'ipv4__ipv4.c';target=profile/fn
spec=r'''/*@
 requires valid_read_string(str);
 requires \initialized(str+(0 .. strlen(str)));
 requires \valid(ipAddr);
 requires \separated(str+(0 .. strlen(str)),ipAddr);
 terminates \true;
 exits \false;
 assigns \result \from str[0 .. strlen(str)],indirect:str,indirect:str[0 .. strlen(str)];
 assigns *ipAddr \from *ipAddr,str[0 .. strlen(str)],indirect:str,indirect:ipAddr,indirect:str[0 .. strlen(str)];
 ensures \result==NO_ERROR || \result==ERROR_INVALID_SYNTAX;
 ensures \result==NO_ERROR ==> \initialized(((uint8_t*)ipAddr)+(0 .. 3));
*/
'''
if args.mode=='bytes':spec=spec.replace(' requires \\valid(ipAddr);',' requires \\valid(ipAddr);\n requires \\valid(((uint8_t*)ipAddr)+(0 .. 3));').replace('assigns *ipAddr \\from *ipAddr,','assigns ((uint8_t*)ipAddr)[0 .. 3] \\from ((uint8_t*)ipAddr)[0 .. 3],')
if args.mode=='guarded':spec=r"""/*@
 requires \valid_read(str);
 requires \initialized(str);
 requires (uint8_t)*str<48 || (uint8_t)*str>57;
 terminates \true;
 exits \false;
 assigns \result \from indirect:str,indirect:*str;
 ensures \result==ERROR_INVALID_SYNTAX;
*/
"""
files=['ipv4/ipv4.c','ipv4/ipv4.h','core/net.h','core/net_misc.h','core/ip.h']
for name in files:
 old=(r/name).read_text();s=old
 if name.startswith('ipv4/'):
  i=s.index('error_t '+fn+'(')
  if name.endswith('.c'):
   a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
  else:s=s[:i]+spec+s[i:]
 if name=='ipv4/ipv4.c' and args.mode!='guarded':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
  body=body.replace('loop invariant -1 <= value <= 255;',r'loop invariant -1 <= value <= 255;'+'\n'+r'       loop invariant terminator: \at(str,Pre)[\at(strlen(str),Pre)]==0;'+'\n'+r'       loop invariant initialized_prefix: \initialized(((uint8_t*)ipAddr)+(0 .. i-1));')
  body=body.replace('//Point to the next character',r'/*@ assert nonzero_before_increment: *str!=0; */'+'\n      '+r'/*@ assert before_terminator: str-\at(str,Pre)<\at(strlen(str),Pre); */'+'\n      //Point to the next character')
  body=body.replace('loop invariant terminator:',r'loop invariant cursor: str==\at(str,Pre)+(str-\at(str,Pre));'+'\n       loop invariant terminator:')
  if args.mode=='bytes':body=body.replace('loop assigns str, i, value, error, *ipAddr;','loop assigns str, i, value, error, ((uint8_t*)ipAddr)[0 .. 3];')
  s=s[:f['body_start']]+body+s[f['end']:]
 if name=='ipv4/ipv4.c' and args.mode=='guarded':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S)
  body=body.replace('while(1)',r'/*@ loop invariant first: str==\at(str,Pre) && i==0 && value== -1; loop assigns error; loop variant 0; */'+'\n   while(1)')
  body=body.replace('//First digit to be decoded?',r'/*@ assert excluded_digit: \false; */'+'\n         //First digit to be decoded?');s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in files:
  if h.endswith('.h'):s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 (view/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'core/net.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='ipv4/ipv4.c';old=subprocess.check_output(a);a[-1]=str(view/'ipv4/ipv4.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=''
for i,(s,ok,bs) in enumerate([('1.2.3.4',True,[1,2,3,4]),('0.0.0.0',True,[0,0,0,0]),('255.255.255.255',True,[255]*4),('000001.002.3.0004',True,[1,2,3,4]),('',False,[]),('1.2.3',False,[]),('1.2.3.4.',False,[]),('1.2.3.256',False,[]),('1..2.3',False,[]),('-1.2.3.4',False,[]),('1.2.3.4x',False,[])]):
 body+='{Ipv4Addr addr=0xa5a5a5a5;error_t error=ipv4StringToAddr('+json.dumps(s)+',&addr);\n/*@ assert result_'+str(i)+': error=='+('NO_ERROR' if ok else 'ERROR_INVALID_SYNTAX')+'; */\n'
 if ok:body+='/*@ assert value_'+str(i)+': '+' && '.join('((uint8_t*)&addr)['+str(j)+']=='+str(x) for j,x in enumerate(bs))+'; */\n'
 body+='}\n'
body+=r'''{char text[8]={'1','.','2','.','3','.',0,0};text[6]=Frama_C_interval(48,57);Ipv4Addr addr;error_t error=ipv4StringToAddr(text,&addr);
/*@ assert interval: error==NO_ERROR && ((uint8_t*)&addr)[3]==text[6]-48; */
}
{Ipv4Addr unwritten;error_t error=ipv4StringToAddr("",&unwritten);
/*@ assert empty: error==ERROR_INVALID_SYNTAX && !\initialized(&unwritten); */
}
/*@ assert deliberately_false: \false; */
'''
if args.mode=='guarded':body=r'''
char c=(char)Frama_C_interval(0,47);error_t error=ipv4StringToAddr(&c,NULL);
/*@ assert low: error==ERROR_INVALID_SYNTAX; */
c=(char)Frama_C_interval(58,127);error=ipv4StringToAddr(&c,NULL);
/*@ assert high: error==ERROR_INVALID_SYNTAX; */
c=(char)Frama_C_interval(-128,-1);error=ipv4StringToAddr(&c,NULL);
/*@ assert negative_char: error==ERROR_INVALID_SYNTAX; */
const char readonly='.';const Ipv4Addr output=0x12345678;error=ipv4StringToAddr(&readonly,(Ipv4Addr*)&output);
/*@ assert readonly_unchanged: error==ERROR_INVALID_SYNTAX && output==0x12345678; */
/*@ assert deliberately_false: \false; */
'''
entry.write_text('#include "'+str(view/'ipv4/ipv4.c')+'"\n#include <__fc_builtin.h>\n_Static_assert(sizeof(Ipv4Addr)==4,"Four-byte output");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('ipv4/ipv4.c')]=str(view/'ipv4/ipv4.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2]
for flag in ['-wp-model','-wp-alias-vars']:
 if flag in a:i=a.index(flag);del a[i:i+2]
a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
