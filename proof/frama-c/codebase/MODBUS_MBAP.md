# Modbus MBAP header parsing

Both functions remain **unreviewed**. With the actual endian helper inlined, the client passes **38/48 independent goals** (11/16runtime checks) and the server **44/59** (14/21runtime checks). The open obligations involve packed-header access through byte-array storage, exact outcomes, frames and initialization. Production C and annotations are unchanged.

The general candidate describes network-byte lengths and protocol IDs directly. It preserves conditional reads and partial initialization: transaction bytes are unused; protocol bytes are read only after the minimum-length check; the server reads the unit identifier only on success. All source-position and wire-field domains remain available. The client accepts wire length1, while the server requires2; this records existing behavior without claiming protocol conformance.

General concrete callers pass4/4each, with98Valid client properties and128Valid server properties, plus one deliberate false assertion each. All seven dependency clauses and114target call preconditions validate. The server caller uses unit17; an earlier symbolic-unit caller remains5/6 with its raw unknown postcondition retained. Contextual packed-pointer warnings prevent treating these callers as general proofs.

Separate **position<7** scopes pass31/31client and38/38server, including all16/21runtime checks. A checked assertion proves the header access unreachable. Their callers pass2/2each, with18Valid properties,16/21Dead properties and one deliberate false assertion; each validates its dependency clause. These scopes do not establish full parser correctness.

**2,359,301 actual handler calls** and **131,072 actual helper calls** pass ASan/UBSan. The independent oracle uses byte arithmetic; checks cover every16-bit length and protocol pattern, source-position endpoints, partial initialization, read-only short contexts and whole-object frames. Ten strict callers, six rejected false postconditions, body/preprocessing audits and31policy/15feature tests pass.

[Evidence](modbus-mbap-results.json); [general candidate](modbus-mbap-general-proof.patch); [short-input candidate](modbus-mbap-short-proof.patch). Candidate patches are not adopted proofs. Their helper views omit contracts only; executable helper bodies are unchanged.

Replay from the project root (use client/server and general/short as needed):

~~~sh
python3 proof/frama-c/codebase/verify_modbus_mbap.py --run proof/frama-c/codebase/out-modbus-mbap-baseline --side client --mode general --unit fixed --out FRESH_CLIENT
python3 proof/frama-c/codebase/verify_modbus_mbap.py --run proof/frama-c/codebase/out-modbus-mbap-baseline --side server --mode short --out FRESH_SERVER_SHORT
python3 proof/frama-c/codebase/verify_modbus_mbap_native.py --run proof/frama-c/codebase/out-modbus-mbap-baseline --side server --out FRESH_NATIVE
~~~
