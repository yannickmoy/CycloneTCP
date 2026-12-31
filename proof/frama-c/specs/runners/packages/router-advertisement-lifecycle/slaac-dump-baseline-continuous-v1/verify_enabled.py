"""Private diagnostic profile: enable the actual SLAAC INFO dump body."""
import pathlib,sys
sys.path.insert(0,str(pathlib.Path.cwd()/"proof/frama-c/codebase"))
import verify_codebase as vc
original=vc.entry_overrides
def overrides(file,text,first_definition=None):
 values=original(file,text,first_definition)
 if file=='ipv6/slaac_misc.c':values.update(SLAAC_TRACE_LEVEL='4')
 return values
vc.entry_overrides=overrides
sys.exit(vc.main())
