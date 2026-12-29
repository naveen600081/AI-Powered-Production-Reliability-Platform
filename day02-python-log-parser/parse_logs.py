#!/usr/bin/env python3
"""Parse structured application logs and emit a JSON health report."""

import json
import re
import sys
from collections import Counter
from pathlib import Path

LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\S+)\s+"
    r"(?P<level>INFO|WARN|ERROR)\s+"
    r"req_id=(?P<req_id>\d+)\s+"
    r"path=(?P<path>\S+)\s+"
    r"status=(?P<status>\d+)\s+"
    r"latency_ms=(?P<latency>\d+)"
)


def percentile(values: list[int], pct: float) -> float:
    if not values:
        return 0.0
    sorted_vals = sorted(values)
    idx = min(int(len(sorted_vals) * pct), len(sorted_vals) - 1)
    return float(sorted_vals[idx])


def analyze_log(log_path: Path) -> dict:
    total = 0
    unparsed = 0
    level_counts: Counter[str] = Counter()
    error_paths: Counter[str] = Counter()
    latencies: list[int] = []

    with log_path.open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line:
                continue
            match = LOG_PATTERN.match(line)
            if not match:
                unparsed += 1
                continue

            total += 1
            level = match.group("level")
            path = match.group("path")
            latency = int(match.group("latency"))

            level_counts[level] += 1
            latencies.append(latency)
            if level == "ERROR":
                error_paths[path] += 1

    error_count = level_counts.get("ERROR", 0)
    error_rate = round((error_count / total) * 100, 2) if total else 0.0

    return {
        "source_file": str(log_path),
        "total_requests": total,
        "unparsed_lines": unparsed,
        "level_counts": dict(level_counts),
        "error_rate_pct": error_rate,
        "latency_ms": {
            "p50": percentile(latencies, 0.50),
            "p95": percentile(latencies, 0.95),
            "max": float(max(latencies)) if latencies else 0.0,
        },
        "top_failing_endpoints": dict(error_paths.most_common(5)),
        "health_status": "DEGRADED" if error_rate >= 5.0 else "HEALTHY",
    }


def main() -> int:
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <path-to-log>", file=sys.stderr)
        return 1

    log_path = Path(sys.argv[1])
    if not log_path.is_file():
        print(f"Error: file not found: {log_path}", file=sys.stderr)
        return 2

    report = analyze_log(log_path)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
