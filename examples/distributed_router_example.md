# Distributed Task Router Example

Task: "Audit an agent workflow for tool latency and hallucination risk."

Subtasks:
- `T1` Observability analyst: identify slow spans
- `T2` Tool-integrity analyst: verify tool schema failures
- `T3` Safety analyst: check prompt-injection vectors

Merge policy: evidence-first, confidence-tie-break.
