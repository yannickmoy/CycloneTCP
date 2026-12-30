# Reject unrepresentable network allocation sizes

Status: applied to `udpAllocBuffer`, `ipAllocBuffer`, `ethAllocBuffer` and `pppAllocBuffer`; actual-body native regression passed. The original source bytes, exact patch and hashes are retained. This is a functional size/capacity repair, not a network-delivery or security claim. No allocator provider, installed model, global compiler configuration or existing helper contract was changed.

## Problem and repair

The four wrappers added protocol-header lengths to caller-controlled `size_t` payload lengths without checking representability. Near SIZE_MAX the sum could wrap and return a small successful buffer shorter than its advertised payload offset. The source-derived defect was already recorded in `proof/frama-c/codebase/NETWORK_ALLOCATION.md`, including 100 native wrapped successes; those earlier observations were explicitly outside its non-wrapping proof domain. They remain historical evidence, not proof of this repair.

Each wrapper now checks `length > SIZE_MAX - headerSize` before its addition and before calling the lower allocator. Ethernet also checks its optional configured port-tag addition before adding that value to the base header size. Unrepresentable requests return NULL without any allocation. Representable-but-too-large requests still use the real allocator/resize/free chain and retain its cleanup and offset behavior.

Offsets retain the original reached-path conventions: Ethernet and PPP failures leave them untouched; the no-link IP profile clears them even on failure, including its new arithmetic rejection. UDP's own new overflow guard occurs before IP is called and leaves the offset untouched (including allowing an unused NULL pointer). If UDP reaches no-link IP and that fails, the offset remains zero as before. These differences are explicit; there is no global failure/no-write promise across profiles. NULL offset on a successful allocation is still outside the valid output-storage domain, and no new initialization or lifetime bridge is assumed.

## Regression

`test.py --out <fresh-directory>` builds the actual original/repaired allocation chain and real no-RTOS malloc/free/SetLength helpers. Two transparent OS allocation/free observers count actual calls and preserve results. There are no fabricated success/failure providers. Original and repaired builds use strict warnings, four explicit profiles (Ethernet IPv6, Ethernet IPv4, PPP IPv6, no-link IPv6), and actual compiler dependency captures before execution.

The repaired suite checks every SIZE_MAX endpoint from0 through 255 below the maximum at each enabled allocator layer, ordinary/split-buffer/capacity boundaries, exact successful offset and logical length, a final payload-byte write, guarded output fields, and matching actual allocation/free counts after success and real capacity failure. Overflow rejection requires zero allocation calls. Plain and ASan/UBSan runs are separate. Four original-code controls fail because SIZE_MAX requests return a nonNULL wrapped buffer. Four isolated plain processes impose a 32 MiB address-space limit and exercise actual allocation failure; retained counts are environment-specific observations, not an allocator/resource theorem.

A self-review interrupted test01 after noticing that its observer compared a pointer value after freeing the pointee. Its full stable input capture, partial results, fixture and interruption reason are retained. The corrected fixture saves a boolean before free; test02 is the independent final run. The old partial program outcomes are not transferred. `validation.json` binds exact current results and raw evidence.

The measured configurations leave IPv4 IPsec disabled; no primitive, cryptographic property or unavailable backend is tested. Existing bounded IP overhead constants and optional feature combinations outside these four profiles are not independently validated by this suite. Native sanitizer success does not settle all alias, ownership, effective-type, alignment or pointer-initialization obligations. Historical WP/Eva results remain tied to their original C/H hashes and are not relabelled as repaired-code certificates.
