#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_message.py <message.json>")
        return 2
    msg = json.loads(Path(sys.argv[1]).read_text())
    required = ["task_id", "agent_role", "summary", "confidence", "evidence"]
    missing = [k for k in required if k not in msg]
    if missing:
        print("invalid: missing", missing)
        return 1
    if not (0 <= float(msg["confidence"]) <= 1):
        print("invalid: confidence out of range")
        return 1
    print("valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
