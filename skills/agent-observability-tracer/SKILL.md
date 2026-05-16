---
name: agent-observability-tracer
description: Add trace/span/event instrumentation, metadata policies, and failure analysis patterns to agent workflows.
---

# Agent Observability Tracer

## Use when
- You need to debug latency, retries, or tool failure behavior.
- You need structured telemetry across agent boundaries.

## Required trace fields
- trace_id
- span_id
- parent_span_id
- agent_role
- action_type
- started_at
- ended_at
- latency_ms
- status
- error

## Failure analysis flow
1. Identify slowest spans.
2. Correlate with tool calls.
3. Classify failure type (timeout, schema, auth, hallucination).
4. Recommend retry/backoff or policy update.

## Safety notes
- Redact secrets/API keys from traces.
- Never log raw user secrets or unrestricted tool responses.

## Example
See `examples/observability_trace_example.md`.
