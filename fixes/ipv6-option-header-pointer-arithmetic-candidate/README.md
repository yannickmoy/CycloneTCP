# IPv6 option-header intermediate pointer

Source-level candidate, not an accepted proof or completed repair. Both successful header parsers add the absolute header offset to a field pointer before subtracting the header base. For a header at byte 40 in exactly 64 bytes, the intermediate is byte 80. The proposed `offsetof` patch avoids that pointer arithmetic.

The original 64-byte fixture remains unchanged and has not been executed. Future 128-byte positive observations are explicitly narrower and do not establish safety for 64-byte backing. Actual-body regression and root-serialized integration remain pending. A third identical expression in RoutingHeader is recorded separately and is not included in this patch. See `record.json` for hashes and scope.
