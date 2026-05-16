#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: check_contract.py <contract.json>")
        return 2
    obj = json.loads(Path(sys.argv[1]).read_text())
    required = ["tool_name", "input_schema", "output_schema", "safety"]
    missing = [k for k in required if k not in obj]
    if missing:
        print("invalid: missing", missing)
        return 1
    print("valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
