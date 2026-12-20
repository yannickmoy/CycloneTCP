import importlib.util
from pathlib import Path
import subprocess
import unittest
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('profile_contract_driver',HERE/'verify_codebase.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class ProfileContractTests(unittest.TestCase):
    def annotation_under(self,file,name,defines):
        text=(m.ROOT/file).read_text();f=next(x for x in m.invmod.definitions(text) if x['name']==name)
        start=text.rfind('/*@',0,f['start']);previous=text.rfind('\n',0,start-1)+1
        region=text[previous:f['start']] if text[previous:start].strip().startswith('#if') else text[start:f['start']]
        run=subprocess.run(['gcc','-E','-C','-P','-x','c','-'],input=defines+region+'void sample(void){}\n',text=True,capture_output=True,check=True)
        return 'assigns' in run.stdout
    def test_info_and_warning_frames_do_not_apply_when_logging_enabled(self):
        for file,name,level in [('ipv4/auto_ip_misc.c','autoIpDumpConfig',4),('ipv6/slaac_misc.c','slaacDumpConfig',4),('ipv6/ipv6_misc.c','ipv6CheckSourceAddr',3)]:
            with self.subTest(name=name):
                definitions=f'#define TRACE_LEVEL {level}\n#define TRACE_LEVEL_DEBUG 5\n#define TRACE_LEVEL_INFO 4\n#define TRACE_LEVEL_WARNING 3\n'
                self.assertFalse(self.annotation_under(file,name,definitions))
    def test_mutex_frames_require_the_actual_no_rtos_port(self):
        for file,name in [('ipv4/ipv4.c','ipv4SetDefaultTtl'),('core/net.c','netLock')]:
            with self.subTest(name=name):
                self.assertFalse(self.annotation_under(file,name,''))
                self.assertTrue(self.annotation_under(file,name,'#define _OS_PORT_NONE_H\n'))
    def test_extended_annotation_guards_do_not_hide_executable_code(self):
        before='void sample(void) {}\n'
        for condition in ['TRACE_LEVEL < TRACE_LEVEL_INFO','TRACE_LEVEL < TRACE_LEVEL_WARNING','defined(_OS_PORT_NONE_H)','defined(_OS_PORT_NONE_H) && !defined(ARP_CHANGE_STATE_HOOK)']:
            with self.subTest(condition=condition):
                guard='#if '+condition+'\n/*@ assigns \\nothing; */\n#endif\n'
                self.assertEqual(m.verify.tokens(before),m.verify.tokens(guard+before))
                self.assertNotEqual(m.verify.tokens(before),m.verify.tokens(guard.replace('#endif','int unrelated;\n#endif')+before))
