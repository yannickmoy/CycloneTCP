"""Run the MQTT-SN REGISTER candidate with the installed libc model's actual strcpy body.
This verifies a model-body diagnostic; it is not a proof of the native libc binary.
"""
import pathlib
base_path=pathlib.Path(__file__).with_name('verify_mqtt_sn_register_format_clean.py')
base=globals().get('__runner_source_path__', lambda value: value)(base_path).read_text()
insert=r'''
# The installed model body is copied verbatim; only ACSL loop hints are added.
import inventory
installed=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c');source=installed.read_text();f=next(x for x in inventory.definitions(source) if x['name']=='strcpy');body=source[f['start']:f['end']]
assert body.lstrip().startswith('char* strcpy(')
loop=r"""/*@
 loop invariant 0<=i<=strlen(src)<=1016;
 loop invariant \valid_read(src+(0 .. strlen(src)));
 loop invariant \initialized(src+(0 .. strlen(src)));
 loop invariant src[strlen(src)]==0;
 loop invariant \forall integer k;0<=k<strlen(src) ==> src[k]!=0;
 loop invariant \valid(dest+(0 .. strlen(src)));
 loop invariant \separated(dest+(0 .. strlen(src)),src+(0 .. strlen(src)));
 loop invariant \forall integer k;0<=k<i ==> dest[k]==src[k];
 loop invariant \initialized(dest+(0 .. i-1));
 loop assigns i,dest[0 .. strlen(src)];
 loop variant strlen(src)-i;
 */
 """
actual=body.replace('for (i = 0;',loop+'for (i = 0;');actual=actual.replace('return dest;',r"""/*@ assert source_end: src[i]==0; */
 /*@ assert source_prefix: \forall integer k;0<=k<i ==> src[k]!=0; */
 /*@ assert source_length: strlen(src)==i; */
 /*@ assert copied_length: strlen(dest)==i; */
 /*@ assert equal_bytes: \forall integer k;0<=k<=i ==> dest[k]==src[k]; */
 return dest;""");assert v.verify.tokens(actual)==v.verify.tokens(body)
libc=view/'libc';libc.mkdir();header=(r/'proof/frama-c/models/string-no-non-escaping/string.h').read_text();i=header.index('extern char *strcpy(');start=header.rfind('/*@',0,i);end=header.index('*/',start)+2;assert not header[end:i].strip();header=header[:start]+header[i:];(libc/'string.h').write_text(header)
# Header relative axiom include resolves identically through this copied sibling.
import shutil
shutil.copyfile(r/'proof/frama-c/models/string-no-non-escaping/__fc_string_axiomatic.h',libc/'__fc_string_axiomatic.h')
model=libc/'strcpy.c';model.write_text('#include "'+str(view/'profile.h')+'"\n#include "'+str(libc/'string.h')+'"\n'+actual+'\n')
v.write_json(w/'model-body.json',{'installed_source':str(installed),'installed_sha256':v.digest(installed),'body_tokens_unchanged':True,'scope':'call-specific strlen(src)<=1016; not general strcpy proof','native_libc_binary_proved':False})
def actual_command(cmd):
 out=[]
 for x in cmd:
  x=x.replace(str(r/'proof/frama-c/models/string-no-non-escaping/string.h'),str(libc/'string.h'))
  out.append(x)
 i=out.index('-then');out[i:i]=[str(model)];out[out.index('-inline-calls')+1]+=',strcpy'
 if '-rte-initialized' in out:out[out.index('-rte-initialized')+1]=fn+',strcpy'
 return out
a=actual_command(a);ev=actual_command(ev);ev+=['-eva-min-loop-unroll','1017']
'''
base=base.replace("extra={wp_src",insert+"\nextra={base_path,installed,wp_src")
exec(compile(base,str(pathlib.Path(__file__)), 'exec'))
