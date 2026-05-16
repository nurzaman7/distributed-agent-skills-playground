#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def clamp(x):
    return max(0, min(5, int(x)))


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: score_run.py <metrics.json>")
        return 2
    m = json.loads(Path(sys.argv[1]).read_text())
    c = clamp(m.get("correctness", 0))
    r = clamp(m.get("reliability", 0))
    l = clamp(m.get("latency_efficiency", 0))
    t = clamp(m.get("tool_use_quality", 0))
    h = clamp(m.get("hallucination_risk_control", 0))
    p = clamp(m.get("prompt_injection_resilience", 0))
    overall = round((c + r + l + t + h + p) / 6, 2)
    print(json.dumps({"overall_score": overall}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
