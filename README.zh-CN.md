# pull-request-ai-review-cost-estimator-20260704

## 解决的痛点
AI code review can unexpectedly send huge diffs and generated files to expensive models.

## 为什么现在值得做
Open-source AI review and coding agents are trending; teams need deterministic spend previews before invoking a model.

## 安装 / 运行
需要 Python 3.9+，运行时无第三方依赖。

```bash
python pull_request_ai_review_cost_estimator.py --help
python pull_request_ai_review_cost_estimator.py examples/sample.diff --model claude-sonnet
```

## 示例
`examples/` 目录提供可直接运行的示例输入。上述命令会输出适合 CI 和 Agent 工作流消费的 JSON 或 Markdown。

## 自检
```bash
python self_check.py
```

## 路线图
- GitHub Action
- language-aware token multipliers
- model price registry updates
- review chunking suggestions

## 许可证
MIT
