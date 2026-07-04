import json, subprocess, sys, pathlib

def test_estimator_counts_and_skips(tmp_path):
    diff='diff --git a/app.py b/app.py\n+++ b/app.py\n+print(1)\n-print(0)\ndiff --git a/package-lock.json b/package-lock.json\n+++ b/package-lock.json\n+{}\n'
    f=tmp_path/'d.diff'; f.write_text(diff)
    r=subprocess.run([sys.executable,'pull_request_ai_review_cost_estimator.py',str(f)],cwd=pathlib.Path(__file__).parents[1],text=True,capture_output=True)
    assert r.returncode==0
    data=json.loads(r.stdout)
    assert data['review_tokens_estimate'] > 0
    assert data['skipped_generated_or_lock_lines'] == 1
