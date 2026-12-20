import unittest
import test_codebase

class FeatureTests(unittest.TestCase):
    module=test_codebase.AcceptanceTests.module
    def test_debug_translation_unit_enables_its_trace_guard(self):
        m=self.module();self.assertTrue(hasattr(m,'entry_overrides'),'entry feature selector missing')
        text='#define TRACE_LEVEL DHCP_TRACE_LEVEL\n#if (IPV4_SUPPORT == ENABLED && DHCP_TRACE_LEVEL >= TRACE_LEVEL_DEBUG)\n'
        self.assertEqual(m.entry_overrides('dhcp/dhcp_debug.c',text,len(text))['DHCP_TRACE_LEVEL'],'5')
    def test_tls_callback_after_first_definition_is_attempted(self):
        m=self.module();self.assertTrue(hasattr(m,'entry_overrides'),'entry feature selector missing')
        text='#if (FTP_CLIENT_SUPPORT == ENABLED)\nvoid f(void){}\n#if (FTP_CLIENT_TLS_SUPPORT == ENABLED)\n'
        flags=m.entry_overrides('ftp/ftp_client.c',text,text.index('void'))
        self.assertEqual(flags['FTP_CLIENT_TLS_SUPPORT'],'ENABLED')
    def test_derived_http_auth_switch_uses_actual_inputs(self):
        m=self.module();self.assertTrue(hasattr(m,'entry_overrides'),'entry feature selector missing')
        flags=m.entry_overrides('http/http_client_auth.c','#if HTTP_CLIENT_AUTH_SUPPORT == ENABLED',100)
        self.assertEqual(flags['HTTP_CLIENT_BASIC_AUTH_SUPPORT'],'ENABLED')
        self.assertEqual(flags['HTTP_CLIENT_DIGEST_AUTH_SUPPORT'],'ENABLED')
    def test_ip_profile_not_overridden(self):
        m=self.module();self.assertTrue(hasattr(m,'entry_overrides'),'entry feature selector missing')
        self.assertEqual(m.entry_overrides('ipv4/ipv4.c','#if NET_RTOS_SUPPORT == ENABLED',100),{})
    def test_dns_sd_enables_its_required_mdns_responder(self):
        flags=self.module().entry_overrides('dns_sd/dns_sd_responder.c','#if DNS_SD_RESPONDER_SUPPORT == ENABLED',100)
        self.assertEqual(flags.get('MDNS_RESPONDER_SUPPORT'),'ENABLED')
