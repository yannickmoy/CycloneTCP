# Compilation environment for the newly available dependencies

The later [HTTP runtime fix replay](RUNTIME_FIXES.md) uses an explicit Linux
64-bit ABI for `http/http_client.c`, while retaining `USE_NO_RTOS`. This makes
Common's `PRIuSIZE` agree with the selected `size_t`; the older compilation
results below retain their original profiles and hashes.

The five remaining SNMP/MIB errors in the dependency subset came from incomplete
generated feature configurations. The source files access fields that their
headers declare only when the corresponding feature is enabled.

| Source | Additional definitions needed over its previous generated profile |
| --- | --- |
| `mibs/snmp_community_mib_impl.c` | `SNMP_V3_SUPPORT=ENABLED` |
| `mibs/snmp_framework_mib_impl.c` | `SNMP_V3_SUPPORT=ENABLED` |
| `mibs/snmp_usm_mib_impl.c` | `SNMP_V3_SUPPORT=ENABLED` |
| `mibs/snmp_vacm_mib_impl.c` | `SNMP_V3_SUPPORT=ENABLED`, `SNMP_AGENT_VACM_SUPPORT=ENABLED` |
| `snmp/snmp_agent_vacm.c` | `SNMP_V3_SUPPORT=ENABLED` (agent/VACM already enabled) |

SNMPv3 enables `contextEngine`, `contextEngineLen`, `contextName`, engine state
and user security fields. Agent VACM enables the group, access and view tables.
The codebase runner now adds these dependencies whenever the relevant MIB or
agent feature is selected. This is the minimal additional configuration tested
over the existing feature-enabled profiles, not a minimal standalone application.

## Available dependencies

Expected sibling layout:

```text
Common/
CycloneCRYPTO/
  config/crypto_config.h
CycloneSSL/
  config/tls_config.h
CycloneTCP/
  config/fs_port_config.h
  config/fs_port_custom.h
```

The codebase runner now includes the existing application configuration directory,
both library roots and their configuration directories. It retains the generated
per-unit `net_config.h` ahead of application configuration directories. External
headers and configurations are included in the input hashes and checked for
changes during a run. Missing dependency directories still produce compiler
diagnostics; the runner does not invent replacement headers.

The filesystem configuration uses Common's custom-port hook to include its real
`fs_port_posix.h`. This selects the POSIX interface even under the proof profile's
`-U__linux__ -U__FreeBSD__` flags. A linked executable must also supply the selected
filesystem implementation, `Common/fs_port_posix.c`.

[dependency-configs.json](dependency-configs.json) preserves the exact supplied
crypto/TLS configuration headers and dependency revisions used for this replay.
They are analysis inputs, not deployment recommendations. In an independent
checkout with the recorded sibling revisions, restore missing configurations from
CycloneTCP with the following command. It refuses to overwrite a different file:

```sh
python3 - <<'PY'
import hashlib, json
from pathlib import Path
record = json.loads(Path('proof/frama-c/codebase/dependency-configs.json').read_text())
for name, item in record['files'].items():
    path = Path(name)
    data = item['text'].encode()
    assert hashlib.sha256(data).hexdigest() == item['sha256']
    if path.exists():
        assert path.read_bytes() == data, 'Existing configuration differs: ' + name
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as stream:
            stream.write(data)
PY
```

For `drivers/pcap/pcap_driver.c`, strict C11 hides the BSD typedefs used by the
installed libpcap headers. The runner adds `-D_DEFAULT_SOURCE=1` for that file.
Frama-C additionally needs access to those headers because it uses `-nostdinc`:
the discovered `/usr/local/include` or `/usr/include` directory is added using
`-idirafter`, preserving Frama-C's own libc models ahead of system headers. The
libpcap headers are included in the frozen input hashes. No replacement libpcap
declarations or implementations are introduced.

## Reproduce the checks

From CycloneTCP, check the five SNMP/MIB files with GCC and Frama-C:

```sh
python3 proof/frama-c/codebase/check_compile_env.py --frama-c \
  --out proof/frama-c/codebase/out-snmp-env
```

To retry every native compilation failure from the earlier assessment:

```sh
python3 proof/frama-c/codebase/check_compile_env.py \
  --all-previous-failures --frama-c \
  --out proof/frama-c/codebase/out-compile-env-replay
```

Output directories must be new. `--files FILE.c ...` selects other production
translation units. Omit `--frama-c` for GCC syntax checks alone. Each unit retains
its generated profile, exact commands, logs and result. The summary records input
hashes, compilation/parsing counts and any excluded function definitions. Exit 1
means at least one prerequisite check failed.

These commands perform `gcc -fsyntax-only` and optionally Frama-C parsing. They
do not link an executable, run Eva/WP, or add functions to the proved count.
The existing proof runner uses the same include paths and profile generation.

## Checked results

The [source-bound results](compile-env-results.json) recheck all 217 C files that
previously failed native compilation (2,953 inventoried function definitions):

| Outcome | C files | Inventoried functions |
| --- | ---: | ---: |
| Native compilation and Frama-C parsing succeeded | 76 | 859 |
| Missing vendor SDK headers | 139 | 2,063 |
| Missing target device/interrupt declarations | 2 | 31 |

The 76 successful files include all 75 crypto/TLS/filesystem files and the libpcap
driver. No selected function definitions were excluded from those parsed files.
The two remaining declaration failures are `drivers/mac/at32f4xx_eth_driver.c`
and `ppp/ppp_hdlc.c`. All 26 codebase infrastructure tests passed. Raw evidence is
under `out-compile-env-final`; the curated JSON can be versioned.

Parsing success permits further analysis but is not a proof: for example, Frama-C
still reports variadic-argument type warnings in the libpcap driver's tracing.
The recorded environment contains actual library headers, not dummy structures
or stubs used to bypass compilation failures.

## Other platforms

The unrelated driver failures need their matching platform environment: vendor
SDK headers and register definitions, device-selection macros, and a suitable
target/compiler configuration. The AT32 driver needs a concrete supported MCU
macro to select its SDK header; PPP HDLC needs declarations and semantics for
its interrupt intrinsics. These are separate platform profiles, not additional
SNMP switches. The host libpcap development headers are now available; its native
and Frama-C header-selection issues are handled as described above.

For subsequent proofs, external functions, hardware registers, DMA and interrupts
also need appropriate contracts or models. Passing these compilation checks alone
does not establish their behavior.
