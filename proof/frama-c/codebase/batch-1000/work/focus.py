"""focus.py FILE FUNC PROPS 'OPTS' PROVER_S LIMIT: WP restricted to some properties; OPTS as in '@@ model'."""
import sys, os, wp
f, fn, props, opts, to, lim = sys.argv[1:7]; mm = wp.prep(f)
r = wp.one(f, fn, to, int(lim), None, {fn: opts}, ('-wp-prop=' + props,)); print(opts, r[2], *r[3], sep='\n')
