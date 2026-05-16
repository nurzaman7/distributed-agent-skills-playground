# distributed-agent-skills-interoperability-lab

An open-source lab for building distributed, interoperable Agent Skills that help LLM agents coordinate, use tools, trace execution, and evaluate reliability across modern AI systems.

## Why this repository

This project is designed for practitioners building multi-agent and tool-using systems who need reusable, portable, and safe skill patterns.

Focus areas:
- distributed agent workflows
- multi-agent task routing
- MCP/tool interoperability
- OpenAPI tool use (including Claude/OpenAI-style tool orchestration)
- tracing and observability
- reliability and hallucination-risk evaluation
- prompt-injection resistance

## Repository layout

```text
distributed-agent-skills-interoperability-lab/
├── README.md
├── skills/
│   ├── distributed-task-router/
│   ├── agent-observability-tracer/
│   ├── mcp-tool-adapter/
│   ├── openapi-claude-agent-connector/
│   └── multi-agent-evaluator/
├── examples/
├── docs/
├── tests/
└── benchmarks/
```

## Skill catalog

| Skill | Core purpose | Primary output | Safety emphasis |
|---|---|---|---|
| `distributed-task-router` | Decompose and route subtasks across specialist agents | routing plan + message schema + merge strategy | boundary control, task-scope isolation |
| `agent-observability-tracer` | Standardize traces, spans, logs, and failure debugging | trace model + instrumentation checklist | redaction, trace integrity |
| `mcp-tool-adapter` | Build MCP-compatible tool interfaces and adapters | tool contract + adapter checklist | schema validation, least privilege |
| `openapi-claude-agent-connector` | Convert OpenAPI/Claude specs into robust tool-use workflows | operation map + execution policy | endpoint allowlist, prompt-injection guardrails |
| `openapi-agent-connector` (alias) | Compatibility alias to the Claude/OpenAPI connector | pointer skill docs | avoids naming friction across teams |
| `multi-agent-evaluator` | Evaluate correctness, reliability, latency, and tool quality | scorecard + risk findings | hallucination/risk gating |

## Quick start

1. Pick a target workflow (routing, observability, MCP, OpenAPI, or evaluation).
2. Open the matching `skills/<skill-name>/SKILL.md`.
3. Apply the checklist and templates from `references/`.
4. Run deterministic validation scripts from `scripts/`.
5. Capture results using the evaluator skill.

## Examples

See:
- `examples/distributed_router_example.md`
- `examples/observability_trace_example.md`
- `examples/mcp_adapter_example.md`
- `examples/openapi_connector_example.md`
- `examples/evaluator_scorecard_example.md`

## Evaluation checklist

Use `docs/evaluation_checklist.md` for consistency across runs:
- correctness
- reliability
- latency profile
- tool-use quality
- hallucination risk
- prompt-injection resilience

## Contributing

See `docs/CONTRIBUTING.md`.

## Roadmap

See `docs/roadmap.md` for planned skills:
- policy-aware planners
- memory consistency guards
- multi-agent security posture scoring
- benchmark corpus for agent-tool interoperability
