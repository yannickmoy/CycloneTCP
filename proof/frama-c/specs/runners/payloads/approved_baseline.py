#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Pinned upstream plus authorized runtime fixes and the diagnostic return temporary."""
from functools import lru_cache
import hashlib
from pathlib import Path
import subprocess
import tempfile

BASE = '28b61194d167b9abc157fdcb62e0adb4c5b36db5'
PATCH = 'proof/frama-c/core/implementation-fixes.patch'
PATCH_SHA256 = 'b968db5cd02b643c51fc87c307f1bd0a23cca8bf2d243cdd8b63207396d6c7cc'
PREFIX_PATCH = 'proof/frama-c/codebase/ipv4-prefix-fix.patch'
PREFIX_PATCH_SHA256 = '9093f497148e1c242e40f140f302f91c34f5275d2a60c4f35c5ada6bb1f2bad3'
RUNTIME_PATCH = 'proof/frama-c/codebase/runtime-fixes.patch'
RUNTIME_PATCH_SHA256 = '292e7c7b1f0c59d1b4474d6a2949760812f51c44fb73977e13e65eff6a645323'
RETURN_TEMPORARY_PATCH = 'proof/frama-c/codebase/ipv4-hole-return-temporary.patch'
RETURN_TEMPORARY_PATCH_SHA256 = '788437713ec68c3b1ff50cf59ee72868ed3e5fb3d252c3907d7a39be6ad5705e'
RAND_RANGE_PATCH = 'proof/frama-c/codebase/rand-range-fix.patch'
RAND_RANGE_PATCH_SHA256 = '5c62d78a1582e8374d22c5646a3e468f47629d2a61f9f9d9635221a43e22bfd8'
MAC_BYTE_SHIFT_PATCH = 'proof/frama-c/codebase/mac-byte-shift-fix.patch'
MAC_BYTE_SHIFT_PATCH_SHA256 = '79f7ba101569fc2c25bf33ebc0e42d4f42b1f24cbbe324aec680481fdddc295f'
MAC_WORD_SHIFT_PATCH = 'proof/frama-c/codebase/mac-word-shift-fix.patch'
MAC_WORD_SHIFT_PATCH_SHA256 = '3f2c5d07ca15cedf59a84a8e59e36a7efc8384c269ffda85f338c60f6e36e60d'
MAC_WORD_SHIFT_FILES = ('drivers/mac/am243x_eth_driver.c',
 'drivers/mac/am335x_eth_driver.c',
 'drivers/mac/am64x_eth_driver.c',
 'drivers/mac/apm32f4xx_eth_driver.c',
 'drivers/mac/aps3_eth_driver.c',
 'drivers/mac/at32f4xx_eth_driver.c',
 'drivers/mac/efm32gg11_eth_driver.c',
 'drivers/mac/esp32_eth_driver.c',
 'drivers/mac/f2838x_eth_driver.c',
 'drivers/mac/f28m35x_eth_driver.c',
 'drivers/mac/fm3_eth1_driver.c',
 'drivers/mac/fm3_eth2_driver.c',
 'drivers/mac/fm4_eth_driver.c',
 'drivers/mac/gd32e5xx_eth_driver.c',
 'drivers/mac/gd32f2xx_eth_driver.c',
 'drivers/mac/gd32f3xx_eth_driver.c',
 'drivers/mac/gd32f4xx_eth_driver.c',
 'drivers/mac/gd32f5xx_eth_driver.c',
 'drivers/mac/gd32h7xx_eth1_driver.c',
 'drivers/mac/gd32h7xx_eth2_driver.c',
 'drivers/mac/lm3s_eth_driver.c',
 'drivers/mac/lpc18xx_eth_driver.c',
 'drivers/mac/lpc43xx_eth_driver.c',
 'drivers/mac/lpc54xxx_eth_driver.c',
 'drivers/mac/m467_eth_driver.c',
 'drivers/mac/m5531_eth_driver.c',
 'drivers/mac/mcxe31_eth_driver.c',
 'drivers/mac/mcxn54_eth_driver.c',
 'drivers/mac/mcxn94_eth_driver.c',
 'drivers/mac/mimxrt1170_eth3_driver.c',
 'drivers/mac/mpfsxxx_eth1_driver.c',
 'drivers/mac/mpfsxxx_eth2_driver.c',
 'drivers/mac/msp432e4_eth_driver.c',
 'drivers/mac/pic32ck_eth_driver.c',
 'drivers/mac/pic32cx_eth_driver.c',
 'drivers/mac/pic32cz_eth_driver.c',
 'drivers/mac/s32k344_eth_driver.c',
 'drivers/mac/sam3x_eth_driver.c',
 'drivers/mac/sam4e_eth_driver.c',
 'drivers/mac/sam7x_eth_driver.c',
 'drivers/mac/sam9263_eth_driver.c',
 'drivers/mac/sam9x6_eth1_driver.c',
 'drivers/mac/sam9x6_eth2_driver.c',
 'drivers/mac/sama5d2_eth_driver.c',
 'drivers/mac/sama5d3_eth1_driver.c',
 'drivers/mac/sama5d3_eth2_driver.c',
 'drivers/mac/sama5d4_eth1_driver.c',
 'drivers/mac/sama5d4_eth2_driver.c',
 'drivers/mac/same53_eth_driver.c',
 'drivers/mac/same54_eth_driver.c',
 'drivers/mac/same70_eth_driver.c',
 'drivers/mac/samv71_eth_driver.c',
 'drivers/mac/sc589_eth1_driver.c',
 'drivers/mac/sc589_eth2_driver.c',
 'drivers/mac/sc594_eth1_driver.c',
 'drivers/mac/sc594_eth2_driver.c',
 'drivers/mac/sc598_eth1_driver.c',
 'drivers/mac/sc598_eth2_driver.c',
 'drivers/mac/sc835_eth_driver.c',
 'drivers/mac/stm32c5xx_eth_driver.c',
 'drivers/mac/stm32f1xx_eth_driver.c',
 'drivers/mac/stm32f2xx_eth_driver.c',
 'drivers/mac/stm32f4xx_eth_driver.c',
 'drivers/mac/stm32f7xx_eth_driver.c',
 'drivers/mac/stm32h5xx_eth_driver.c',
 'drivers/mac/stm32h7rsxx_eth_driver.c',
 'drivers/mac/stm32h7xx_eth_driver.c',
 'drivers/mac/stm32mp13xx_eth1_driver.c',
 'drivers/mac/stm32mp13xx_eth2_driver.c',
 'drivers/mac/stm32mp1xx_eth_driver.c',
 'drivers/mac/stm32mp2xx_eth1_driver.c',
 'drivers/mac/stm32mp2xx_eth2_driver.c',
 'drivers/mac/stm32n6xx_eth_driver.c',
 'drivers/mac/str912_eth_driver.c',
 'drivers/mac/tc2xx_eth_driver.c',
 'drivers/mac/tc3xx_eth_driver.c',
 'drivers/mac/tm4c129_eth_driver.c',
 'drivers/mac/xmc4400_eth_driver.c',
 'drivers/mac/xmc4500_eth_driver.c',
 'drivers/mac/xmc4700_eth_driver.c',
 'drivers/mac/xmc4800_eth_driver.c',
 'drivers/mac/zynq7000_eth_driver.c')
MAC_BYTE_SHIFT_FILES = ('drivers/eth/adin1110_driver.c', 'drivers/eth/adin1111_driver.c', 'drivers/eth/lan8650_driver.c', 'drivers/eth/lan8651_driver.c', 'drivers/eth/lan9250_driver.c', 'drivers/eth/ncn26010_driver.c', 'drivers/eth/ncv7410_driver.c', 'drivers/mac/am243x_eth_driver.c', 'drivers/mac/am335x_eth_driver.c', 'drivers/mac/am64x_eth_driver.c', 'drivers/mac/avr32_eth_driver.c', 'drivers/mac/m2sxxx_eth_driver.c', 'drivers/mac/m487_eth_driver.c', 'drivers/mac/mcf5225x_eth_driver.c', 'drivers/mac/mcimx6ul_eth1_driver.c', 'drivers/mac/mcimx6ul_eth2_driver.c', 'drivers/mac/mcxe24_eth_driver.c', 'drivers/mac/mimxrt1020_eth_driver.c', 'drivers/mac/mimxrt1040_eth_driver.c', 'drivers/mac/mimxrt1050_eth_driver.c', 'drivers/mac/mimxrt1060_eth1_driver.c', 'drivers/mac/mimxrt1060_eth2_driver.c', 'drivers/mac/mimxrt1160_eth1_driver.c', 'drivers/mac/mimxrt1160_eth2_driver.c', 'drivers/mac/mimxrt1170_eth1_driver.c', 'drivers/mac/mimxrt1170_eth2_driver.c', 'drivers/mac/mk6x_eth_driver.c', 'drivers/mac/mk7x_eth_driver.c', 'drivers/mac/mkv5x_eth_driver.c', 'drivers/mac/mpc5748_eth1_driver.c', 'drivers/mac/mpc5748_eth2_driver.c', 'drivers/mac/mpc5777_eth_driver.c', 'drivers/mac/nuc472_eth_driver.c', 'drivers/mac/omapl138_eth_driver.c', 'drivers/mac/ra6_eth_driver.c', 'drivers/mac/ra8_eth_driver.c', 'drivers/mac/rm57_eth_driver.c', 'drivers/mac/rx62n_eth_driver.c', 'drivers/mac/rx63n_eth_driver.c', 'drivers/mac/rx65n_eth_driver.c', 'drivers/mac/rza1_eth_driver.c', 'drivers/mac/rza2_eth1_driver.c', 'drivers/mac/rza2_eth2_driver.c', 'drivers/mac/s32k148_eth_driver.c', 'drivers/mac/s5d9_eth_driver.c', 'drivers/mac/s7g2_eth1_driver.c', 'drivers/mac/s7g2_eth2_driver.c', 'drivers/mac/tms570_eth_driver.c', 'drivers/switch/adin2111_driver.c', 'drivers/switch/ksz8563_driver.c', 'drivers/switch/ksz8565_driver.c', 'drivers/switch/ksz8567_driver.c', 'drivers/switch/ksz9477_driver.c', 'drivers/switch/ksz9563_driver.c', 'drivers/switch/ksz9567_driver.c', 'drivers/switch/ksz9893_driver.c', 'drivers/switch/ksz9896_driver.c', 'drivers/switch/ksz9897_driver.c', 'drivers/switch/lan9303_driver.c', 'drivers/switch/lan9353_driver.c', 'drivers/switch/lan9354_driver.c', 'drivers/switch/lan9355_driver.c', 'drivers/switch/lan9370_driver.c', 'drivers/switch/lan9646_driver.c')
MAC_THIRD_ADDRESS_PATCH = 'proof/frama-c/codebase/mac-third-address-fix.patch'
MAC_THIRD_ADDRESS_PATCH_SHA256 = 'b0801935efcc31b5fe1b34acd82733b35d1fb5ba7e1278374249c84705242c59'
FILES = ('core/bsd_socket_options.c', 'core/tcp_misc.c', 'ipv4/ipv4_misc.c',
         'mibs/mib_common.c', 'http/http_client.c', 'snmp/snmp_agent_message.c',
         'ipv4/ipv4_frag.c', 'core/net_misc.c') + MAC_BYTE_SHIFT_FILES + tuple(name for name in MAC_WORD_SHIFT_FILES
                                    if name not in MAC_BYTE_SHIFT_FILES)
INPUTS = ['proof/frama-c/approved_baseline.py', PATCH, PREFIX_PATCH, RUNTIME_PATCH, RETURN_TEMPORARY_PATCH, RAND_RANGE_PATCH, MAC_BYTE_SHIFT_PATCH, MAC_WORD_SHIFT_PATCH, MAC_THIRD_ADDRESS_PATCH]
SPI_BYTE_SHIFT_PATCH = 'proof/frama-c/codebase/spi-byte-shift-fix.patch'
SPI_BYTE_SHIFT_PATCH_SHA256 = '9f556c57450ff265c82cc0934f272499d41200b8f794763204eabf4090f61371'
SPI_BYTE_SHIFT_FILES = ('drivers/eth/adin1110_driver.c', 'drivers/eth/adin1111_driver.c', 'drivers/eth/lan8650_driver.c', 'drivers/eth/lan8651_driver.c', 'drivers/eth/lan9250_driver.c', 'drivers/eth/ncn26010_driver.c', 'drivers/eth/ncv7410_driver.c', 'drivers/switch/adin2111_driver.c', 'drivers/switch/ksz8563_driver.c', 'drivers/switch/ksz8565_driver.c', 'drivers/switch/ksz8567_driver.c', 'drivers/switch/ksz9477_driver.c', 'drivers/switch/ksz9563_driver.c', 'drivers/switch/ksz9567_driver.c', 'drivers/switch/ksz9893_driver.c', 'drivers/switch/ksz9896_driver.c', 'drivers/switch/ksz9897_driver.c', 'drivers/switch/lan9370_driver.c', 'drivers/switch/lan9646_driver.c', 'drivers/switch/sja1105_driver.c')
FILES += tuple(name for name in SPI_BYTE_SHIFT_FILES if name not in FILES)
INPUTS += [SPI_BYTE_SHIFT_PATCH]
MQTT_BYTE_SAFETY_PATCH = 'proof/frama-c/codebase/mqtt-byte-safety-fixes.patch'
MQTT_BYTE_SAFETY_PATCH_SHA256 = '9f129e4296137e12a1b44aee367e41b17aadc70a0edf16985ca949f8da2cf58b'
FILES += ('mqtt_sn/mqtt_sn_client.c', 'mqtt_sn/mqtt_sn_message.c')
INPUTS += [MQTT_BYTE_SAFETY_PATCH]
REPAIR_PATCH = 'fixes/approved-baseline-20261228/implementation.patch'
REPAIR_PATCH_SHA256 = '820f2aac16eb89f3fc0a2b88cce5d6161f5c2e38cf993616258d75d7910748bd'
REPAIR_FILES = ('coap/coap_debug.c', 'coap/coap_server_observe.c', 'core/bsd_socket.h', 'core/bsd_socket_misc.c', 'core/ethernet.c', 'core/ip.c', 'core/udp.c', 'dhcp/dhcp_client_misc.c', 'dhcp/dhcp_common.c', 'dhcp/dhcp_debug.c', 'dhcpv6/dhcpv6_client_misc.c', 'dhcpv6/dhcpv6_common.c', 'dhcpv6/dhcpv6_debug.c', 'dns/dns_common.c', 'dns/dns_debug.c', 'dns_sd/dns_sd_responder_misc.c', 'http/http_common.c', 'igmp/igmp_debug.c', 'igmp/igmp_snooping.c', 'igmp/igmp_snooping_misc.c', 'ipv6/ipv6.c', 'mdns/mdns_responder_misc.c', 'mibs/mib_common.c', 'mld/mld_debug.c', 'modbus/modbus_client_pdu.c', 'modbus/modbus_server_pdu.c', 'mqtt/mqtt_client.c', 'mqtt/mqtt_client_misc.c', 'mqtt/mqtt_client_packet.c', 'mqtt_sn/mqtt_sn_client_message.c', 'mqtt_sn/mqtt_sn_debug.c', 'netbios/nbns_common.c', 'ntp/ntp_debug.c', 'ppp/ppp.c')
FILES += tuple(name for name in REPAIR_FILES if name not in FILES)
DEPENDENCY_SOURCES = {'../Common/debug.c': {'reference': 'fixes/approved-baseline-20261228/expected-dependencies/Common/debug.c', 'sha256': '1cd342e40421183c2ffeb82d4f2f457daff356608cef6031fb396ccfe95f19ab'}, '../CycloneCRYPTO/encoding/oid.c': {'reference': 'fixes/approved-baseline-20261228/expected-dependencies/CycloneCRYPTO/encoding/oid.c', 'sha256': 'a0f692bcad68c56fcda9298dfb130b9042f03554d67f133a36adad74c2bc9ad7'}, '../CycloneCRYPTO/encoding/oid.h': {'reference': 'fixes/approved-baseline-20261228/expected-dependencies/CycloneCRYPTO/encoding/oid.h', 'sha256': '8f55e3f35d26b72c0881040695ce8ebcf75ef3a3ca46afd0e689f52138cac883'}}
INPUTS += [REPAIR_PATCH] + [v["reference"] for v in DEPENDENCY_SOURCES.values()]
DHCPV6_FOLLOWUP_PATCH = 'fixes/dhcpv6-combined-20261230/implementation.patch'
DHCPV6_FOLLOWUP_PATCH_SHA256 = '85198fc7054023a1d7497359f3d7b5eb1d1782b5b6a09899f53557378f2908ff'
FILES += ('dhcpv6/dhcpv6_relay.c',)
INPUTS += [DHCPV6_FOLLOWUP_PATCH]
DNS_SD_FOLLOWUP_PATCH = 'fixes/dns-sd-combined-20261230/implementation.patch'
DNS_SD_FOLLOWUP_PATCH_SHA256 = '73b613f4fcab3cab9701614f2abf78871f48ad3399aa9425751438a58b52ba89'
INPUTS += [DNS_SD_FOLLOWUP_PATCH]
TFTP_FOLLOWUP_PATCH = 'fixes/tftp-combined-20261230/implementation.patch'
TFTP_FOLLOWUP_PATCH_SHA256 = 'b4b947c1070dab3ab9e5c252897bece0980df0a9f3598c9a2061ffe1e05236be'
FILES += ('tftp/tftp_client.c',)
INPUTS += [TFTP_FOLLOWUP_PATCH]
CONFIG_SHA256 = {
    'config/fs_port_config.h': 'ca31568f7c1207914bb566c043f3168d68e2a985e98900c2a418a818b1ea4b9b',
    'config/fs_port_custom.h': '7ca9a8eef540176f43af8c8b2aafb4cf015aca4f57db79fbf9e065ac19eb83aa',
}
INPUTS += list(CONFIG_SHA256)

@lru_cache(maxsize=2)
def corrected_sources(root, patch_bytes):
    with tempfile.TemporaryDirectory(prefix='cyclonetcp-approved-fixes-') as td:
        folder = Path(td)
        for name in FILES:
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(subprocess.check_output(['git', 'show', BASE + ':' + name], cwd=root))
        subprocess.run(['git', 'apply', '--check', '-'], input=patch_bytes, cwd=folder, check=True, capture_output=True)
        subprocess.run(['git', 'apply', '-'], input=patch_bytes, cwd=folder, check=True, capture_output=True)
        return {name: (folder / name).read_text(errors='surrogateescape') for name in FILES}

def expected_source(root, name):
    # These user-supplied POSIX configuration headers were added after BASE.
    # Pin their complete bytes; do not exempt new production files from review.
    if name in CONFIG_SHA256:
        data = (root / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != CONFIG_SHA256[name]:
            raise RuntimeError('Approved filesystem configuration differs: ' + name)
        return data.decode()
    patch_bytes = (root / PATCH).read_bytes()
    if hashlib.sha256(patch_bytes).hexdigest() != PATCH_SHA256:
        raise RuntimeError('Authorized implementation patch differs from its reviewed digest')
    prefix_bytes = (root / PREFIX_PATCH).read_bytes()
    if hashlib.sha256(prefix_bytes).hexdigest() != PREFIX_PATCH_SHA256:
        raise RuntimeError('Authorized IPv4 prefix patch differs from its reviewed digest')
    runtime_bytes = (root / RUNTIME_PATCH).read_bytes()
    if hashlib.sha256(runtime_bytes).hexdigest() != RUNTIME_PATCH_SHA256:
        raise RuntimeError('Authorized runtime patch differs from its reviewed digest')
    temporary_bytes = (root / RETURN_TEMPORARY_PATCH).read_bytes()
    if hashlib.sha256(temporary_bytes).hexdigest() != RETURN_TEMPORARY_PATCH_SHA256:
        raise RuntimeError('Authorized return-temporary refactoring differs from its reviewed digest')
    range_bytes = (root / RAND_RANGE_PATCH).read_bytes()
    if hashlib.sha256(range_bytes).hexdigest() != RAND_RANGE_PATCH_SHA256:
        raise RuntimeError('Authorized random-range runtime patch differs from its reviewed digest')
    mac_shift_bytes = (root / MAC_BYTE_SHIFT_PATCH).read_bytes()
    if hashlib.sha256(mac_shift_bytes).hexdigest() != MAC_BYTE_SHIFT_PATCH_SHA256:
        raise RuntimeError('Authorized MAC-byte shift patch differs from its reviewed digest')
    mac_word_shift_bytes = (root / MAC_WORD_SHIFT_PATCH).read_bytes()
    if hashlib.sha256(mac_word_shift_bytes).hexdigest() != MAC_WORD_SHIFT_PATCH_SHA256:
        raise RuntimeError('Authorized MAC-word shift patch differs from its reviewed digest')
    mac_third_address_bytes = (root / MAC_THIRD_ADDRESS_PATCH).read_bytes()
    if hashlib.sha256(mac_third_address_bytes).hexdigest() != MAC_THIRD_ADDRESS_PATCH_SHA256:
        raise RuntimeError('Authorized MAC-third-address patch differs from its reviewed digest')
    spi_shift_bytes = (root / SPI_BYTE_SHIFT_PATCH).read_bytes()
    if hashlib.sha256(spi_shift_bytes).hexdigest() != SPI_BYTE_SHIFT_PATCH_SHA256:
        raise RuntimeError('Authorized SPI-byte shift patch differs from its reviewed digest')
    mqtt_bytes = (root / MQTT_BYTE_SAFETY_PATCH).read_bytes()
    if hashlib.sha256(mqtt_bytes).hexdigest() != MQTT_BYTE_SAFETY_PATCH_SHA256:
        raise RuntimeError('Authorized MQTT byte-safety patch differs from its reviewed digest')
    repair_bytes = (root / REPAIR_PATCH).read_bytes()
    if hashlib.sha256(repair_bytes).hexdigest() != REPAIR_PATCH_SHA256:
        raise RuntimeError("Authorized implementation repair patch differs from its pinned digest")
    dhcpv6_followup_bytes = (root / DHCPV6_FOLLOWUP_PATCH).read_bytes()
    if hashlib.sha256(dhcpv6_followup_bytes).hexdigest() != DHCPV6_FOLLOWUP_PATCH_SHA256:
        raise RuntimeError('Authorized DHCPv6 follow-up patch differs from its pinned digest')
    dns_sd_followup_bytes = (root / DNS_SD_FOLLOWUP_PATCH).read_bytes()
    if hashlib.sha256(dns_sd_followup_bytes).hexdigest() != DNS_SD_FOLLOWUP_PATCH_SHA256:
        raise RuntimeError('Authorized DNS-SD follow-up patch differs from its pinned digest')
    tftp_followup_bytes = (root / TFTP_FOLLOWUP_PATCH).read_bytes()
    if hashlib.sha256(tftp_followup_bytes).hexdigest() != TFTP_FOLLOWUP_PATCH_SHA256:
        raise RuntimeError('Authorized TFTP follow-up patch differs from its pinned digest')
    if name in FILES:
        return corrected_sources(root, patch_bytes + prefix_bytes + runtime_bytes + temporary_bytes + range_bytes + mac_shift_bytes + mac_word_shift_bytes + mac_third_address_bytes + spi_shift_bytes + mqtt_bytes + repair_bytes + dhcpv6_followup_bytes + dns_sd_followup_bytes + tftp_followup_bytes)[name]
    # Some upstream driver comments use legacy encodings. Preserve every byte
    # while comparing C tokens instead of rejecting an otherwise unchanged file.
    return subprocess.check_output(['git', 'show', BASE + ':' + name], cwd=root).decode(
        'utf-8', errors='surrogateescape')


def expected_dependency_source(root, name):
    """Pinned authorized dependency source; annotations remain freely comparable."""
    entry = DEPENDENCY_SOURCES[name]
    data = (root / entry['reference']).read_bytes()
    if hashlib.sha256(data).hexdigest() != entry['sha256']:
        raise RuntimeError('Authorized dependency reference differs: ' + name)
    return data.decode('utf-8', errors='surrogateescape')
