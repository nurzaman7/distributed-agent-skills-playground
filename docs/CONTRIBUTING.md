# Contributing Guide

## Scope
Contributions should improve portability, safety, and practical interoperability of agent skills.

## Standards
- Keep `SKILL.md` instructions concise and deterministic.
- Include one runnable validation script when useful.
- Add at least one safety note (prompt injection, data exfiltration, or tool abuse).
- Prefer schema-first references (`.json`, `.yaml`, checklist markdown).

## PR checklist
- [ ] Updated `SKILL.md`
- [ ] Added/updated `references/`
- [ ] Validation script runs locally
- [ ] Example usage included in `examples/`
- [ ] Safety notes explicit
