#!/usr/bin/env python3
# Compatibility entry point; maintained source is in specs/runners/payloads.
# Keep this path for historical CLI/import consumers; use source_path for inspection.
__import__("runpy").run_path(str(__import__("pathlib").Path(__file__).absolute().parents[1] / "specs/runners/loader.py"))["exec_legacy"](globals(), 'codebase/verify_bsd_multicast_interface_stubs_native_contexts.py')
