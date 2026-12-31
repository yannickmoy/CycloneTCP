# ICMP Echo/Error logger source preparation

Current reserved primary pair, explicit future DEBUG profile separate from original ambient diagnostic. Echo reads exactly8fixed prefix bytes (type/code/checksum/identifier/sequence). Error reads5prefix bytes (type/code/checksum/uint8parameter); unused[3] and data are not read and must not require initialization. No packet-length guard in either logger. Trace-off return-only bodies are a separate profile.

Use actual noRTOS scheduler/endian and libc printing. No network callback/provider implementation is substituted. Ordinary ProcessEchoRequest and SendErrorMessage helpers/callers remain distinct. Preserve storage/alias/field-reread order and packed representation limitations. Baseline fixed15s, all substantive schedules90s/1s/par1; source/readiness only until concrete matched candidate/importer/headers/argv maps. No old IPv4 or NTP result is proof transfer.
