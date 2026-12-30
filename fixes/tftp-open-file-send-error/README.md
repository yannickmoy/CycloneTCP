# TFTP request rejection and retries

`tftpClientOpenFile` discarded the RRQ/WRQ formatter result and entered the
request-sent state even when the filename/mode could not be formatted. The
applied [patch](implementation.patch) propagates `ERROR_INVALID_PARAMETER`,
closes the connection, and restores the closed state. Other send errors retain
the existing request-sent/retry behavior, including transient allocation failure.

The original [proposal](PROPOSAL.md) and `repair.patch` closed on every send
error. They remain historical evidence; that broader change is not applied.

[Combined validation and source binding](../tftp-combined-20261230/README.md)
records permanent rejection, transient failure/recovery, and retry exhaustion
using the actual send, allocation and retry bodies. Native success is scoped
regression evidence; general formal and caller obligations remain explicit.
