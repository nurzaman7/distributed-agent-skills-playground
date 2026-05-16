#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: summarize_traces.py <trace.jsonl>")
        return 2
    rows = [json.loads(x) for x in Path(sys.argv[1]).read_text().splitlines() if x.strip()]
    if not rows:
        print("no traces")
        return 0
    lat = [float(r.get("latency_ms", 0)) for r in rows]
    err = [r for r in rows if r.get("status") == "error"]
    print("count", len(rows))
    print("avg_latency_ms", round(sum(lat) / len(lat), 3))
    print("error_count", len(err))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
