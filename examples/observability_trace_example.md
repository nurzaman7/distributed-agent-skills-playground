# Agent Observability Tracer Example

Trace flow:
- root span: coordinator
- child span: openapi tool call
- child span: summarizer response

Collected fields:
- trace_id, span_id, latency_ms, status, error
