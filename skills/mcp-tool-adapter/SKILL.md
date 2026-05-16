---
name: mcp-tool-adapter
description: Design MCP-compatible tool interfaces, adapter mappings, and invocation safety policies.
---

# MCP Tool Adapter

## Use when
- Agent tools must interoperate through MCP-compatible contracts.
- You need predictable tool I/O schemas across clients.

## Workflow
1. Define canonical tool signature.
2. Map external provider/tool schema to canonical schema.
3. Validate inputs before invocation.
4. Normalize outputs into stable response envelope.

## Adapter contract
Use `references/mcp_tool_contract.json`.

## Safety notes
- Enforce allowlist for callable tools.
- Strip or reject tool arguments containing policy override attempts.
- Require schema validation before tool dispatch.

## Example
See `examples/mcp_adapter_example.md`.
