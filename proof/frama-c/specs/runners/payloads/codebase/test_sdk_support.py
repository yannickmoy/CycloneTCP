import hashlib
from pathlib import Path
import subprocess
import tempfile
import unittest
import sdk_support as sdk


class SdkSupportTests(unittest.TestCase):
    def test_streamed_digest_matches_full_content(self):
        with tempfile.TemporaryDirectory() as temporary:
            path=Path(temporary)/'input';data=b'x'*(1024*1024+31);path.write_bytes(data)
            self.assertEqual(sdk.file_digest(path),hashlib.sha256(data).hexdigest())

    def test_template_output_is_checked(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);(root/'template.h').write_text('#define ENABLE 0\n')
            value=sdk.SdkProfiles.__new__(sdk.SdkProfiles)
            value.root=root;value.sdk_root=root;value.commits={}
            value.profiles={'driver.c':{'repositories':[], 'config_recipes':['config.h'],
                'feature_overrides':{},'extra_args':['-I${PROFILE_CONFIG}']}}
            value.manifest={'scope':'host profile','config_recipes':{'config.h':{
                'kind':'copy_template','source':'${SDK_ROOT}/template.h',
                'replacements':[['ENABLE 0','ENABLE 1']],
                'sha256':hashlib.sha256(b'#define ENABLE 1\n').hexdigest()}}}
            result=value.prepare('driver.c',root/'out')
            self.assertEqual((root/'out/profile-config/config.h').read_text(),'#define ENABLE 1\n')
            self.assertIn(str(root/'out/profile-config/config.h'),result['configuration_sha256'])
            (root/'template.h').write_text('#define ENABLE 2\n')
            with self.assertRaises(ValueError):value.prepare('driver.c',root/'out')

    def test_modified_vendor_checkout_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary);repo=root/'vendor';repo.mkdir()
            subprocess.run(['git','init','-q',str(repo)],check=True)
            header=repo/'vendor.h';header.write_text('#define VALUE 1\n')
            subprocess.run(['git','-C',str(repo),'add','vendor.h'],check=True)
            subprocess.run(['git','-C',str(repo),'-c','user.name=Proof Test',
                '-c','user.email=proof-test@example.invalid','commit','-qm','fixture'],check=True)
            revision=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()
            value=sdk.SdkProfiles.__new__(sdk.SdkProfiles);value.sdk_root=root
            value.repositories=['vendor'];value.commits={'vendor':revision}
            value.manifest={'repositories':{'vendor':{'commit':revision}}}
            value.inputs={str(header):sdk.file_digest(header)}
            value.check()
            header.write_text('#define VALUE 2\n')
            with self.assertRaises(ValueError):value.check()
