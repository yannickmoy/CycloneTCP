"""Private diagnostic profile: enable the actual IPv6 extension parsing with the captured DEBUG feature profile."""
import pathlib,sys
sys.path.insert(0,str(pathlib.Path.cwd()/"proof/frama-c/codebase"))
import verify_codebase as vc
original=vc.entry_overrides
def overrides(file,text,first_definition=None):
 values=original(file,text,first_definition)
 if file in ['ipv6/ipv6.c','ipv6/ipv6_frag.c']:values.update(IPV6_TRACE_LEVEL='5')
 return values
vc.entry_overrides=overrides
original_flags=vc.native_flags
def flags(file,common,config):
 values=original_flags(file,common,config)
 if file in ['ipv6/ipv6.c','ipv6/ipv6_frag.c']:
  # Explicit captured Linux x86_64 profile: size_t and PRIuSIZE must agree.
  values=[x for x in values if x!='-U__linux__']
  values.append('-D__linux__=1')
 return values
vc.native_flags=flags
sys.exit(vc.main())
