import importlib.util
from pathlib import Path
import subprocess
import sys
import unittest

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(HERE))
spec=importlib.util.spec_from_file_location('review_driver',HERE/'verify_codebase.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class ReviewFixTests(unittest.TestCase):
    def test_added_source_or_proof_input_rejected(self):
        self.assertTrue(hasattr(m,'check_input_set'),'input-set check not implemented')
        for extra in ['ipv4/new.c','ipv6/new.h','proof/frama-c/codebase/new.py']:
            with self.subTest(extra=extra),self.assertRaises(ValueError):
                m.check_input_set({'ipv4/a.c':'old'},{'ipv4/a.c':'old',extra:'new'})
    def test_profile_only_frames_disappear_when_trace_or_hook_enabled(self):
        cases=[('core/ethernet.c','ethDumpHeader','#define TRACE_LEVEL 5\n#define TRACE_LEVEL_DEBUG 5\n'),
               ('core/tcp_misc.c','tcpDumpHeader','#define TRACE_LEVEL 5\n#define TRACE_LEVEL_DEBUG 5\n'),
               ('core/udp.c','udpDumpHeader','#define TRACE_LEVEL 5\n#define TRACE_LEVEL_DEBUG 5\n'),
               ('ipv4/ipv4.c','ipv4DumpHeader','#define TRACE_LEVEL 4\n#define TRACE_LEVEL_DEBUG 4\n'),
               ('ipv4/arp_cache.c','arpChangeState','#define ARP_CHANGE_STATE_HOOK(a,b) side_effect()\n'),
               ('ipv6/ndp_cache.c','ndpChangeState','#define NDP_CHANGE_STATE_HOOK(a,b) side_effect()\n'),
               ('ipv6/ipv6_misc.c','ipv6ChangeAddrState','#define IPV6_CHANGE_ADDR_STATE_HOOK(a,b) side_effect()\n')]
        for file,name,defines in cases:
            with self.subTest(name=name):
                text=(ROOT/file).read_text();f=next(f for f in m.invmod.definitions(text) if f['name']==name)
                start=text.rfind('/*@',0,f['start']);previous=text.rfind('\n',0,start-1)+1
                region=text[previous:f['start']] if text[previous:start].strip().startswith('#if') else text[start:f['start']]
                p=subprocess.run(['gcc','-E','-C','-P','-x','c','-'],input=defines+region+'void sample(void){}\n',text=True,capture_output=True,check=True)
                self.assertNotIn('assigns',p.stdout,'profile-specific frame remains active outside its proved configuration')
    def test_annotation_guard_is_token_neutral_but_guarded_code_is_not(self):
        before='void sample(void) {}\n'
        guard='#if TRACE_LEVEL < TRACE_LEVEL_DEBUG\n/*@ assigns \\nothing; */\n#endif\n'
        self.assertEqual(m.verify.tokens(before),m.verify.tokens(guard+before))
        changed=guard.replace('#endif','int unrelated;\n#endif')+before
        self.assertNotEqual(m.verify.tokens(before),m.verify.tokens(changed))

if __name__=='__main__':unittest.main()
