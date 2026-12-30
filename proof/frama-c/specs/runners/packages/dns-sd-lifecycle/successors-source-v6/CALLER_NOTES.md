# Actual caller additions to prospective source notes

`netTick` in core/net_misc.c reaches Tick only after incrementing the DNS-SD tick counter and comparing the threshold. It loops over the live interface count/list, invokes actual Tick per interface and resets the counter after the loop. Prior mDNS and other protocol work and later timer callbacks remain in the full body. A finite clock/context fixture is not a general netTick contract or lifetime/preservation bridge.

The actual no-RTOS osGetSystemTime path uses the volatile systemTicks when measured Linux/FreeBSD/Windows platform branches are absent. Tick samples it once after caching interface and before reading service count; actual ChangeState can sample again. Do not equate these samples or infer branch selection from a fixture's nominal due/future label. Only functional random-delay call obligations are in scope; no randomness-quality or cryptographic work.

`mdnsResponderProcessQuery` reaches ParseQuestion after dnsParseName, a question-width check, question-pointer formation and an actual mdnsResponderParseQuestion call. It stops on either parser error, updates offset only after both return, and later rereads qdcount. Those prior calls may affect aliased query/response/interface storage unless their actual contracts establish preservation. DNS-SD's own NULL-context early return must remain possible while query/question/response are unused; zero count or bad class still occurs after its reached qclass/qtype/TTL/source-port reads.

The full formatter/comparison/callback closure is pending. Source-only preparation transfers no earlier proof acceptance. No new target analysis or native program has run.
