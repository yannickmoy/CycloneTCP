# TFTP server stop candidate

In the no-RTOS profile, `tftpServerStop` closes the connection table and listener
but leaves `running` set. `tftpServerStart` rejects a context whose `running`
field is nonzero. This is a source-review observation, not a confirmed native
lifecycle failure or an applied repair.

The [source-bound record](record.json) identifies the unchanged worker/main
source and relevant definitions. Review the intended lifecycle and test actual
Init/Start/Stop/Start and the RTOS branch before choosing an implementation change.
The unfinished Init/Start investigation is not counted as a completed submission.
