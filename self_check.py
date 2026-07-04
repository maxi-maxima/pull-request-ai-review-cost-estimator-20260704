#!/usr/bin/env python
import subprocess, sys, json
cmd=[sys.executable, 'pull_request_ai_review_cost_estimator.py'] + ['examples/sample.diff','--model','claude-sonnet']
r=subprocess.run(cmd, text=True, capture_output=True)
print(r.stdout, end='')
if r.stderr:
    print(r.stderr, file=sys.stderr, end='')
if r.returncode != 0:
    print(f"expected exit code 0, got {r.returncode}", file=sys.stderr)
    raise SystemExit(1)
print("SELF_CHECK_OK")
