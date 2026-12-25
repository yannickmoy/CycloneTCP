# Clock replay input-freeze audit

[Evidence](clock-body-freeze-audit-results.json), [driver patch](clock-body-freeze-audit.patch).

The HTTP state, timer-start and timer-query body/helper/dependency drivers now explicitly hash generated configuration, command and contract-interface inputs. Previous source manifests omitted some of these generated inputs; there is no evidence they changed during earlier runs. Production C, contracts and installed models are unchanged.

Fresh body replays pass 18 HTTP checks, 26 netStartTimer checks (13 in each of two profiles) and 36 timer-query checks: 80 checks across six profile replays, not 80 unique function goals. Each workflow also passes two actual-clock helper goals. All 14 target From locations validate, as do the clock dependency in each caller and the three netStartTimer dependency locations in the TCP profile. Original-versus-stripped-header preprocessing and original-versus-current source preprocessing match. Explicit generated-input hashes remain unchanged in every phase. 31 policy and 12 feature tests pass.

This audit refreshes only the listed body, helper and dependency checks. Historical modular, caller and native tests retain their original source-bound records. Ordinary modular clock-result initialization gaps remain open. Rerun the corresponding verify_*_{body,helpers,dependencies}.py drivers with the parent run and fresh output directories to replay.
