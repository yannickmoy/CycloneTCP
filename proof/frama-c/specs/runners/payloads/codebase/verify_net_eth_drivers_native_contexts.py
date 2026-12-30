import pathlib,shlex,sys,re,argparse,json
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser();p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--extra-entry',type=pathlib.Path,nargs='*',default=[]);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();builtins=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/__fc_builtin.h');s=builtins.read_text();assert re.search(r'extern int Frama_C_interval\(int min, int max\)',s);assert re.search(r'extern unsigned long long Frama_C_unsigned_long_long_interval\(\s*unsigned long long min, unsigned long long max\)',s);decl='#include <limits.h>\nextern int Frama_C_interval(int min, int max);\nextern unsigned long long Frama_C_unsigned_long_long_interval(unsigned long long min, unsigned long long max);\n';src=run/'core__net.c/native-command.txt';extra={src,builtins,run/'core__net.c/config/net_config.h'};views=[]
for item in json.load((b/'net-eth-drivers-contexts.json').open()):
 fn=item['fn']
 entry=b/'contexts'/('net_eth_driver_'+fn+'.c');text=entry.read_text();assert text.count('#include <__fc_builtin.h>')==1;view=out/(fn+'.c');view.write_text(text.replace('#include <__fc_builtin.h>',decl));views.append((fn,entry,view));extra|={entry,view}
for entry in args.extra_entry:
 text=entry.read_text();assert text.count('#include <__fc_builtin.h>')==1;fn=entry.parent.name+'_extra';view=out/(fn+'.c');view.write_text(text.replace('#include <__fc_builtin.h>',decl));views.append((fn,entry,view));extra|={entry,view}
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
for fn,entry,view in views:
 a=shlex.split(src.read_text());a[-1]=str(view);a.insert(1,'-Werror=incompatible-pointer-types');v.command_run(a,out,fn)
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after,'all_contexts_native_type_checked':True,'adapter':'Only the Frama-C builtin header is replaced by matching native prototypes; no implementation or context statements are changed.'});assert before==after;print(len(views),'native context type checks passed.')
