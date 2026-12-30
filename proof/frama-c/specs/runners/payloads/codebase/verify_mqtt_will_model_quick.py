"""Run the identifier candidate with the installed libc model's actual strcpy body.
This verifies a model-body diagnostic; it is not a proof of the native libc binary. Both copy declaration contracts are omitted.
"""
import pathlib
base_path=pathlib.Path(__file__).with_name('verify_mqtt_will_message.py')
base=globals().get('__runner_source_path__', lambda value: value)(base_path).read_text()
insert=r'''
# The installed model body is copied verbatim; only ACSL loop hints are added.
import inventory
installed=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c');source=installed.read_text();f=next(x for x in inventory.definitions(source) if x['name']=='strcpy');body=source[f['start']:f['end']]
assert body.lstrip().startswith('char* strcpy(')
loop=r"""/*@
 loop invariant 0<=i<=\at(strlen(src),LoopEntry)<=MQTT_CLIENT_MAX_WILL_TOPIC_LEN;
 loop invariant \valid_read(src+(0 .. \at(strlen(src),LoopEntry)));
 loop invariant \initialized(src+(0 .. \at(strlen(src),LoopEntry)));
 loop invariant src[\at(strlen(src),LoopEntry)]==0;
 loop invariant \forall integer k;0<=k<\at(strlen(src),LoopEntry) ==> src[k]!=0;
 loop invariant \valid(dest+(0 .. \at(strlen(src),LoopEntry)));
 loop invariant \separated(dest+(0 .. \at(strlen(src),LoopEntry)),src+(0 .. \at(strlen(src),LoopEntry)));
 loop invariant \forall integer k;0<=k<i ==> dest[k]==src[k];
 loop invariant source_bytes: \forall integer k;0<=k<=\at(strlen(src),LoopEntry) ==> src[k]==\at(src[k],LoopEntry);
 loop invariant initialized_memory: \forall char *p;\valid_read(p) && \separated(p,&i) && \initialized{LoopEntry}(p) ==> \initialized(p);
 loop invariant outside_bytes: \forall char *p;\valid_read(p) && \separated(p,&i) && \separated(p,dest+(0 .. \at(strlen(src),LoopEntry))) ==> *p==\at(*p,LoopEntry);
 loop invariant \initialized(dest+(0 .. i-1));
 loop assigns i,dest[0 .. \at(strlen(src),LoopEntry)];
 loop variant \at(strlen(src),LoopEntry)-i;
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
mf=next(x for x in inventory.definitions(source) if x['name']=='memcpy');mbody=source[mf['start']:mf['end']];mplain=re.sub(r'/\*@.*?\*/','',mbody,flags=re.S)
ml=r"""/*@
 loop invariant 0<=i<=n<=MQTT_CLIENT_MAX_WILL_PAYLOAD_LEN;
 loop invariant \valid((char*)dest+(0 .. n-1));
 loop invariant \valid_read((char*)src+(0 .. n-1));
 loop invariant \initialized((char*)src+(0 .. n-1));
 loop invariant \separated((char*)dest+(0 .. n-1),(char*)src+(0 .. n-1));
 loop invariant \forall integer k;0<=k<i ==> ((char*)dest)[k]==\at(((char*)src)[k],LoopEntry);
 loop invariant \forall integer k;0<=k<n ==> ((char*)src)[k]==\at(((char*)src)[k],LoopEntry);
 loop invariant \initialized((char*)dest+(0 .. i-1));
 loop invariant outside_bytes: \forall char *p;\valid_read(p) && \separated(p,&i) && \separated(p,(char*)dest+(0 .. n-1)) ==> *p==\at(*p,LoopEntry);
 loop invariant initialized_memory: \forall char *p;\valid_read(p) && \separated(p,&i) && \initialized{LoopEntry}(p) ==> \initialized(p);
 loop assigns i,((char*)dest)[0 .. n-1];
 loop variant n-i;
 */
 """
mactual=mplain.replace('for (size_t i = 0;',ml+'for (size_t i = 0;');assert v.verify.tokens(mactual)==v.verify.tokens(mbody)
i=header.index('extern void *memcpy(');start=header.rfind('/*@',0,i);end=header.index('*/',start)+2;assert not header[end:i].strip();header=header[:start]+header[i:];(libc/'string.h').write_text(header)
model=libc/'strcpy.c';model.write_text('#include "'+str(view/'profile.h')+'"\n#include "'+str(libc/'string.h')+'"\n'+actual+'\n'+mactual+'\n')
v.write_json(w/'model-body.json',{'installed_source':str(installed),'installed_sha256':v.digest(installed),'body_tokens_unchanged':True,'scope':'call-specific strcpy strlen(src)<=16 and memcpy n<=16; not general library proofs','native_libc_binary_proved':False})
def actual_command(cmd):
 out=[]
 for x in cmd:
  x=x.replace(str(r/'proof/frama-c/models/string-no-non-escaping/string.h'),str(libc/'string.h'))
  out.append(x)
 i=out.index('-then');out[i:i]=[str(model),'-inline-calls','strcpy,memcpy']
 if '-rte-initialized' in out:out[out.index('-rte-initialized')+1]=fn+',strcpy,memcpy'
 return out
a=actual_command(a);ev=actual_command(ev)
'''
base=base.replace("extra={wp_src",insert+"\na[a.index('-wp-timeout')+1]='1'\nextra={base_path,installed,wp_src")
base=base.replace('timeout=180','timeout=240')
exec(compile(base,str(pathlib.Path(__file__)), 'exec'))
