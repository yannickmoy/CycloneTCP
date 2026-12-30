# Installed-model capture qualification

The earlier parallel model manifests used extension filters. They included C/H, MLW/WHY and Frama-C .driver files, but omitted installed Why3 .drv/.gen files and some detection/configuration files. Consequently, those manifests establish stability of the files they list; they do not establish complete installed-share input coverage for the historical runs.

The fifteen primary investigations in the [qualification index](parallel-model-coverage-qualification.json) retain their original result bytes, goal counts, failures, native controls and scopes. They remain reviewed=false and do not become general certificates. The main queue carries an explicit provenance qualification link. Complete historical installed-share provenance is unestablished; a new replay with full capture is needed to close that limitation. No current hash audit is presented as proof of past file contents.

Future replays use [model_freeze_all.py](parallel-model-capture/model_freeze_all.py). It captures every file under /opt/frama-c/share/frama-c, /opt/frama-c/share/why3 and /home/moy/.opam/default/share/why3, plus the six resolved tool executable files and its own script. Both content hashes and file inventories/resolutions are compared before and after the command. The first capture-only audit passed with751 installed share files and758 total inputs. That audit executed no proof and supplies no retroactive proof coverage. Its exact metadata/hashes are in parallel-model-capture.

The run-local why3.conf files name partial_prover executable/version entries, not explicit driver paths. An actual SNTP helper replay traced sixteen opened driver/configuration files, including Why3 .drv/.gen and provers-detection-data.conf. All sixteen path/hash pairs match the coordinator full-share capture; see the [trace audit](parallel-model-capture/opened-driver-audit.json) and [opened-file list](parallel-model-capture/opened-why3-drivers.json). This confirms that the omitted file classes are used, without establishing their historical contents. The replay explicitly selected Typed; loading membytes_le.driver does not establish Bytes selection or acceptance. Earlier v1/v2 wrappers, manifests and qualification-index bytes remain unchanged. The capture scope is installed share files and selected executable files, rather than a complete operating-system image.

From an isolated CycloneTCP root, wrap the intended replay command as follows, using a fresh output directory and preserving one active Frama-C process and one prover job:

```sh
python3 ASSETS/model_freeze_all.py --out FRESH_FULL_SHARE_FREEZE -- python3 REPLAY_DRIVER ...
```

This qualification changes provenance metadata and documentation only. It does not modify production C/H, installed models, the target registry, historical result JSON or the investigation counts.
