"""Original automatic feature resolver; propagate actual verifier return."""
import pathlib,sys
sys.path.insert(0,str(pathlib.Path.cwd()/"proof/frama-c/codebase"))
import verify_codebase as vc
sys.exit(vc.main())
