# pull-request-ai-review-cost-estimator-20260704

## Pain point
AI code review can unexpectedly send huge diffs and generated files to expensive models.

## Why now
Open-source AI review and coding agents are trending; teams need deterministic spend previews before invoking a model.

## Install / run
Requires Python 3.9+ and no runtime dependencies.

```bash
python pull_request_ai_review_cost_estimator.py --help
python pull_request_ai_review_cost_estimator.py examples/sample.diff --model claude-sonnet
```

## Example
See `examples/` for runnable sample input. The command above prints machine-readable JSON or Markdown suitable for CI and agent workflows.

## Self-check
```bash
python self_check.py
```

## Roadmap
- GitHub Action
- language-aware token multipliers
- model price registry updates
- review chunking suggestions

## License
MIT
