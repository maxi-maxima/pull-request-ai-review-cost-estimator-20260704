#!/usr/bin/env python
import argparse, json, re, sys
PRICES={'gpt-5.5':(2.0,8.0),'gpt-4.1':(2.0,8.0),'claude-sonnet':(3.0,15.0),'gemini-pro':(1.25,5.0)}
SKIP=re.compile(r'(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|dist/|build/|\.min\.js)')

def estimate(diff):
    files={}; current=None
    for line in diff.splitlines():
        if line.startswith('+++ b/'):
            current=line[6:]; files.setdefault(current, {'added':0,'removed':0,'skipped': bool(SKIP.search(current))})
        elif current and line.startswith('+') and not line.startswith('+++'): files[current]['added']+=1
        elif current and line.startswith('-') and not line.startswith('---'): files[current]['removed']+=1
    useful=sum((v['added']+v['removed']) for v in files.values() if not v['skipped'])
    skipped=sum((v['added']+v['removed']) for v in files.values() if v['skipped'])
    tokens=max(1,int(useful*18+len(files)*120))
    return files,tokens,skipped

def main(argv=None):
    p=argparse.ArgumentParser(description='Estimate AI code review token and dollar cost from a unified diff.')
    p.add_argument('diff', nargs='?', default='-'); p.add_argument('--model', default='gpt-5.5')
    a=p.parse_args(argv); diff=sys.stdin.read() if a.diff=='-' else open(a.diff,encoding='utf-8').read()
    files,tokens,skipped=estimate(diff); inp,out=PRICES.get(a.model,PRICES['gpt-5.5'])
    cost=(tokens/1_000_000*inp)+(tokens*0.25/1_000_000*out)
    print(json.dumps({'model':a.model,'review_tokens_estimate':tokens,'estimated_usd':round(cost,6),'skipped_generated_or_lock_lines':skipped,'files':files},indent=2))
if __name__=='__main__': main()
