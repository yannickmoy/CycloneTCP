# Prospective native lifecycle scope

Unexecuted fixture predictions: four original/candidate plain/sanitized programs,
each34 target cases (32Init calls/28Deinit calls), plus2 direct actual empty-mutex
calls. The24 normal combinations cover1/2/3services and announcement-count,
TTL and callback-value variations. One settings-inside-service-storage case is
an explicit compiler/ABI observation; one declared-const settings case, six
guarded early exits and two isolated Deinit cases remain separately identifiable.
Unused sparse fields contain poison bytes, not Eva-uninitialized values.

Five exact-type checked observers delegate to actual memset, netLock/netUnlock
and osAcquireMutex/osReleaseMutex. No successful provider or fabricated return
is used. The registered callback is copied but unexecuted; its fixture body
aborts if called and has a direct abort control. Actual Init/Deinit source bodies
remain unchanged. Use -fno-builtin-memset to retain observable calls to actual
libc; it is a recorded compiler flag, not a replacement model.

Control modes1/2/4/5/6/7 concern invalid storage, helper domain, write protection
or source separation; modes3/9/10/11 are deliberately false functional claims;
mode12 directly checks the abort callback. These yield22 planned negative
observations across two sanitized builds, with exact categories determined only
from actual raw logs. Mode8 is separately classified: overlapping incompatible
NetInterface/context views can fault on the live unlock reread or complete under
the captured compiler's alias treatment. Its two outcomes are observations,
never evidence for a portable effective-type/provenance theorem or an enforced
candidate exclusion. No failed expected result is silently relabeled.

The candidate permits settings/service storage overlap because all settings
copies precede clearing. It excludes context/source-field and context/attachment
overlaps for the stated preservation/postconditions; these are explicit theorem
scope restrictions, not a universal proof that every excluded alias is invalid.
Byte/padding comparisons are finite ABI checks. Deinit's semantic candidate
asserts zero bytes, not that memset creates portable NULL pointer values.

No allocation-failure/resource test is proposed for these allocation-free
production bodies. Fixture allocations do not establish a production ownership
or resource theorem. Native compilation, consumed-header capture, source/token
identity, actual linked-library coverage and strict diagnostics must precede all
program executions. No count or result in this file is an observed outcome.
