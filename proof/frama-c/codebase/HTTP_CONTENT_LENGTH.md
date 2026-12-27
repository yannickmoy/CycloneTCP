# HTTP Content-Length parsing

`httpClientParseContentLengthField` remains generally unproved: **24/29 independent goals**, including **3/7 runtime checks**. The open obligations concern the conversion result/end-pointer initialization and the subsequent pointer read. The installed `strtoul` contract does not assign or initialize `endptr` in its no-conversion behavior; other behaviors give readable position and same-base facts without precise initialized-prefix coverage. Its numeric classification is opaque. No library model was changed.

The chunked-encoding bypass closes **30/30**, including all seven generated runtime goals under that scope. Its full caller closes **11/11**, with 38 Valid properties, 11 Dead properties and one deliberately false assertion; the single dependency clause validates. It accepts both signed ranges of nonzero flags, read-only contexts, uninitialized body/metadata and NULL input. The original conversion branch remains present with a checked exclusion assertion. The general combined run remains 6/9, with 55 Valid, six Unknown and one deliberate false; three dependencies remain Unknown.

**528,910 native calls** pass ASan/UBSan: 397,839 active conversions, 65,536 bypass calls and 65,535 read-only calls. An independent manual decimal/sign/whitespace/overflow oracle checks ordered conversion, body write and endpoint read, errno and full context frames. Inputs include full-width numeric samples, overflow boundaries, partial initialization and 4,096 aliases.

Aliasing changes observable behavior. When input points into `bodyLen`, `"x"` and `"1a"` return success because the body write clears the byte inspected afterward; `"-1"` returns a syntax error because the write replaces its terminator. The contracts retain these aliases. Ordinary empty strings and all-digit overflow strings also return success on this profile (overflow stores ULONG_MAX). These observations are not a claim of HTTP protocol compliance, and executable code is unchanged.

Three strict caller compilations, three false postconditions (covering both behaviors), parsed-body/token/preprocessing audits, stable hashes, 31 policy tests and 15 feature tests pass. The original baseline timeout and all raw statuses are retained. The function remains unreviewed.

[Evidence](http-content-length-results.json); [general candidate](http-content-length-general-proof.patch); [bypass candidate](http-content-length-bypass-proof.patch). Candidate patches include the forced profile; replay generates it automatically.

~~~sh
python3 proof/frama-c/codebase/verify_http_content_length.py --run proof/frama-c/codebase/out-http-content-length-baseline --scope general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_http_content_length.py --run proof/frama-c/codebase/out-http-content-length-baseline --scope bypass --out FRESH_BYPASS
python3 proof/frama-c/codebase/verify_http_content_length_native.py --run proof/frama-c/codebase/out-http-content-length-baseline --out FRESH_NATIVE
~~~
