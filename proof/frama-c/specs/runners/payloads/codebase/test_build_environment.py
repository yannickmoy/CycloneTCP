from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import verify_codebase as driver


class BuildEnvironmentTests(unittest.TestCase):
    def test_http_size_format_profile_matches_x86_64_linux(self):
        flags=driver.native_flags('http/http_client.c',Path('/common'),Path('/config'))
        self.assertIn('-D__linux__=1',flags)
        self.assertNotIn('-U__linux__',flags)
        other=driver.native_flags('http/ssi.c',Path('/common'),Path('/config'))
        self.assertIn('-U__linux__',other)

    def test_changed_external_configuration_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary)/'CycloneTCP'; root.mkdir()
            config=root.parent/'CycloneCRYPTO/config'; config.mkdir(parents=True)
            header=config/'crypto_config.h'; header.write_text('#define FEATURE 1\n')
            hashes=driver.dependency_hashes(root)
            self.assertIn('../CycloneCRYPTO/config/crypto_config.h',hashes)
            header.write_text('#define FEATURE 0\n')
            with self.assertRaises(ValueError):
                driver.check_hashes(root,hashes)

    def test_new_external_header_changes_the_frozen_input_set(self):
        with tempfile.TemporaryDirectory() as temporary:
            root=Path(temporary)/'CycloneTCP'; root.mkdir()
            library=root.parent/'CycloneSSL'; library.mkdir()
            before=driver.dependency_hashes(root)
            (library/'new.h').write_text('typedef int NewType;\n')
            with self.assertRaises(ValueError):
                driver.check_input_set(before,driver.dependency_hashes(root))

    def test_application_config_does_not_shadow_generated_profile(self):
        generated=Path('/generated/config')
        application=Path('/application/config')
        with patch.object(driver,'dependency_include_dirs',return_value=[application]):
            flags=driver.native_flags('http/ssi.c',Path('/common'),generated)
        self.assertLess(flags.index('-I'+str(generated)),flags.index('-I'+str(application)))
