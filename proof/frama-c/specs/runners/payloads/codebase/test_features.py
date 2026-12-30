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
    def test_coap_server_profile_includes_observer_implementation(self):
        m=self.module()
        for file in ('coap/coap_server.c', 'coap/coap_server_request.c'):
            flags=m.entry_overrides(file,(m.ROOT/file).read_text())
            self.assertEqual(flags['COAP_SERVER_SUPPORT'],'ENABLED')
            self.assertEqual(flags['COAP_SERVER_OBSERVE_SUPPORT'],'ENABLED')
        client=m.entry_overrides('coap/coap_client.c',
                                (m.ROOT/'coap/coap_client.c').read_text())
        self.assertNotIn('COAP_SERVER_OBSERVE_SUPPORT',client)
    def test_dns_sd_enables_its_required_mdns_responder(self):
        flags=self.module().entry_overrides('dns_sd/dns_sd_responder.c','#if DNS_SD_RESPONDER_SUPPORT == ENABLED',100)
        self.assertEqual(flags.get('MDNS_RESPONDER_SUPPORT'),'ENABLED')
    def test_snmp_mibs_enable_the_struct_fields_they_access(self):
        for feature in ('SNMP_MIB_SUPPORT', 'SNMP_COMMUNITY_MIB_SUPPORT', 'SNMP_FRAMEWORK_MIB_SUPPORT',
                        'SNMP_USM_MIB_SUPPORT', 'SNMP_VACM_MIB_SUPPORT', 'SNMP_AGENT_VACM_SUPPORT'):
            with self.subTest(feature=feature):
                text='#if '+feature+' == ENABLED\n'
                flags=self.module().entry_overrides('mibs/example.c',text,len(text))
                self.assertEqual(flags.get('SNMP_V3_SUPPORT'),'ENABLED')
                if feature=='SNMP_VACM_MIB_SUPPORT':
                    self.assertEqual(flags.get('SNMP_AGENT_VACM_SUPPORT'),'ENABLED')

    def test_function_selection_does_not_enable_earlier_body_features(self):
        m=self.module()
        text=(m.ROOT/'http/http_client.c').read_text()
        all_functions=m.invmod.definitions(text)
        expected=m.entry_overrides('http/http_client.c',text,
                                   min(f['start'] for f in all_functions))
        actual=m.entry_overrides('http/http_client.c',text)
        self.assertEqual(actual,expected)
        self.assertEqual(actual['HTTP_CLIENT_TLS_SUPPORT'],'ENABLED')
        self.assertNotIn('HTTP_CLIENT_AUTH_SUPPORT',actual)
        # An implementation using the selected later function as the cutoff
        # would incorrectly enable an inner branch from httpClientInit.
        later=next(f for f in all_functions if f['name']=='httpClientSetTimeout')
        incorrect=m.entry_overrides('http/http_client.c',text,later['start'])
        self.assertIn('HTTP_CLIENT_AUTH_SUPPORT',incorrect)

    def test_snmp_selector_profile_exercises_all_declared_choices(self):
        flags = self.module().entry_overrides(
            'snmp/snmp_agent_usm.c', '#if SNMP_AGENT_SUPPORT == ENABLED', 100)
        for name in ['MD5', 'SHA1', 'SHA224', 'SHA256', 'SHA384', 'SHA512']:
            self.assertEqual(flags['SNMP_' + name + '_SUPPORT'], 'ENABLED')

    def test_ethernet_llc_profile_exercises_registration_bodies(self):
        m = self.module()
        self.assertEqual(m.entry_overrides('core/ethernet.c', ''),
                         {'ETH_LLC_SUPPORT': 'ENABLED'})
        for file in ['core/net.c', 'core/udp.c', 'ipv4/ipv4.c', 'ipv6/ipv6.c']:
            self.assertEqual(m.entry_overrides(file, ''), {})

    def test_tcp_misc_profile_exercises_window_scale(self):
        m = self.module()
        self.assertEqual(m.entry_overrides('core/tcp_misc.c', ''),
                         {'TCP_WINDOW_SCALE_SUPPORT': 'ENABLED'})
        self.assertEqual(m.entry_overrides('core/tcp.c', ''), {})

    def test_http_client_profile_exercises_authentication_state_setters(self):
        flags = self.module().entry_overrides('http/http_client.c',
                    (self.module().ROOT/'http/http_client.c').read_text())
        self.assertEqual(flags['HTTP_CLIENT_BASIC_AUTH_SUPPORT'], 'ENABLED')
        self.assertEqual(flags['HTTP_CLIENT_DIGEST_AUTH_SUPPORT'], 'ENABLED')
        self.assertNotIn('HTTP_CLIENT_AUTH_SUPPORT', flags)

    def test_bsd_receive_buffer_profile_exercises_window_scale(self):
        m=self.module()
        self.assertEqual(m.entry_overrides('core/bsd_socket_options.c', ''), {'TCP_WINDOW_SCALE_SUPPORT': 'ENABLED'})
        self.assertEqual(m.entry_overrides('core/net.c', ''), {})

    def test_core_socket_receive_buffer_profile_exercises_window_scale(self):
        m=self.module()
        self.assertEqual(m.entry_overrides('core/socket.c', ''), {'TCP_WINDOW_SCALE_SUPPORT': 'ENABLED'})
        self.assertEqual(m.entry_overrides('core/tcp.c', ''), {})

    def test_lldp_mib_enables_its_actual_management_implementation(self):
        m=self.module()
        flags=m.entry_overrides('mibs/lldp_mib_impl.c', (m.ROOT/'mibs/lldp_mib_impl.c').read_text())
        self.assertEqual(flags['LLDP_MIB_SUPPORT'], 'ENABLED')
        self.assertEqual(flags['LLDP_SUPPORT'], 'ENABLED')
