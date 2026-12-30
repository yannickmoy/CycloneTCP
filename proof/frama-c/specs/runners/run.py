#!/usr/bin/env python3
"""Portable entry point for canonical Frama-C runners and generators."""
import argparse
import json
import sys
from loader import run, provenance

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--provenance', action='store_true', help='print source resolution without executing')
parser.add_argument('runner', help='legacy-relative Python path, e.g. codebase/verify_codebase.py')
parser.add_argument('arguments', nargs=argparse.REMAINDER)
args = parser.parse_args()
if args.provenance:
    print(json.dumps(provenance(args.runner), indent=2))
else:
    arguments = args.arguments[1:] if args.arguments[:1] == ['--'] else args.arguments
    try:
        run(args.runner, arguments)
    except ValueError as error:
        parser.error(str(error))
