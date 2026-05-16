#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: extract_operations.py <openapi.json>")
        return 2
    spec = json.loads(Path(sys.argv[1]).read_text())
    paths = spec.get("paths", {})
    for p, methods in paths.items():
        for m, op in methods.items():
            opid = op.get("operationId", f"{m}_{p}")
            print(f"{opid}\t{m.upper()}\t{p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
