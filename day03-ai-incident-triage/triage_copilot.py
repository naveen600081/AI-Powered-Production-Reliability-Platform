#!/usr/bin/env python3
"""Human-approved AI-SRE incident triage copilot (zero-cost local mode)."""

import json
import sys
from pathlib import Path


def build_llm_prompt(report: dict) -> str:
    """Build a structured SRE triage prompt ready for any LLM backend."""
    return (
        "You are a Senior SRE incident commander.\n"
        "Analyze the following service health report and provide:\n"
        "1. Likely root cause (max 2 sentences)\n"
        "2. Immediate read-only diagnostic commands\n"
        "3. Safe remediation options requiring human approval\n\n"
        f"Health Report:\n{json.dumps(report, indent=2)}\n"
    )


def generate_local_triage(report: dict) -> dict:
    """Deterministic fallback triage for $0 local testing."""
    error_rate = report.get("error_rate_pct", 0.0)
    endpoints = report.get("top_failing_endpoints", {})
    p95 = report.get("latency_ms", {}).get("p95", 0.0)

    if error_rate >= 20.0:
        severity = "SEV-1"
    elif error_rate >= 5.0:
        severity = "SEV-2"
    else:
        severity = "SEV-4"

    top_endpoint = next(iter(endpoints), "none")
    return {
        "severity": severity,
        "summary": (
            f"Error rate is {error_rate}% with p95 latency at {p95} ms. "
            f"Primary failing endpoint: {top_endpoint}."
        ),
        "recommended_checks": [
            f"Inspect upstream dependencies and logs for {top_endpoint}",
            "Check recent deployments and pod/container restart counts",
            "Verify database/Redis connection pool saturation",
        ],
        "proposed_action": "Page on-call engineer and generate incident ticket (dry-run).",
        "requires_human_approval": True,
    }


def main() -> int:
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <path-to-health-report.json>", file=sys.stderr)
        return 1

    report_path = Path(sys.argv[1])
    if not report_path.is_file():
        print(f"Error: file not found: {report_path}", file=sys.stderr)
        return 2

    report = json.loads(report_path.read_text(encoding="utf-8"))
    triage = generate_local_triage(report)
    prompt = build_llm_prompt(report)

    print("=== AI-SRE TRIAGE BRIEF ===")
    print(json.dumps(triage, indent=2))
    print("\n=== GENERATED LLM PROMPT (READY FOR API) ===")
    print(prompt)

    decision = input("Approve proposed dry-run action? [y/N]: ").strip().lower()
    if decision == "y":
        print("APPROVED: Logged dry-run incident escalation.")
        return 0

    print("REJECTED: No automated action taken.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
