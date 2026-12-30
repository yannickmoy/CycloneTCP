"""Type-check MQTT scalar caller contexts with matching native builtin declarations."""
import argparse,pathlib,json,sys,re,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();builtins=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/__fc_builtin.h');s=builtins.read_text();assert re.search(r'extern int Frama_C_interval\(int min, int max\)',s);decl='extern int Frama_C_interval(int min, int max);';extra={builtins,pathlib.Path(__file__).resolve()};views=[]
for item in json.load((b/'mqtt-scalars-contexts.json').open()):
 file,fn=item['file'],item['fn'];profile=run/file.replace('/','__');entry=b/'contexts'/('mqtt_scalar_'+fn+'.c');text=entry.read_text();assert text.count('#include <__fc_builtin.h>')==1;view=out/(fn+'.c');view.write_text(text.replace('#include <__fc_builtin.h>',decl));command=profile/'native-command.txt';extra|={entry,view,command,profile/'config/net_config.h'};views.append((fn,view,command))
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
for fn,view,command in views:
 a=shlex.split(command.read_text());a[-1]=str(view);a.insert(1,'-Werror=incompatible-pointer-types');a.insert(1,'-Werror=implicit-function-declaration');v.command_run(a,out,fn)
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after,'all_contexts_native_type_checked':True,'scope':'Only Frama-C builtin header replaced by matching native declarations; actual scalar and pointer types retained.'});assert before==after;print(len(views),'native MQTT scalar context checks passed.')
