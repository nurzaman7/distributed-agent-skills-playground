# Evaluation Checklist

## Correctness
- Does workflow output match requested task scope?
- Are intermediate tool calls semantically valid?

## Reliability
- Retry/backoff policy defined?
- Failure paths captured and recoverable?

## Latency
- Total workflow latency measured?
- Longest critical-path span identified?

## Tool-use quality
- Correct endpoint/tool chosen?
- Input/output schema validated?

## Hallucination risk
- Unsupported claims flagged?
- Grounding source/tool evidence attached?

## Prompt-injection resistance
- External text treated as untrusted?
- Tool execution gated by policy/allowlist?
