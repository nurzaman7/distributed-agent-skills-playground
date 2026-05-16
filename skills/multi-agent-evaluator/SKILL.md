---
name: multi-agent-evaluator
description: Evaluate multi-agent workflows for correctness, reliability, latency, hallucination risk, and tool-use quality.
---

# Multi-Agent Evaluator

## Use when
- You need objective quality checks across agent runs.
- You want reproducible scoring and regression detection.

## Scoring dimensions
- correctness (0-5)
- reliability (0-5)
- latency efficiency (0-5)
- tool-use quality (0-5)
- hallucination risk (inverse score)
- prompt-injection resilience (0-5)

## Output format
Use `references/evaluation_scorecard_template.yaml`.

## Safety notes
- Treat unsupported claims as high-risk findings.
- Explicitly track whether external text altered tool policy.

## Example
See `examples/evaluator_scorecard_example.md`.
