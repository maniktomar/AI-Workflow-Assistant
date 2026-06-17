"""Markdown report builder for the AI Agent Workflow Assistant."""

from __future__ import annotations

import json
from datetime import datetime, timezone


def build_markdown_report(workflow: dict) -> str:
    """Build a comprehensive Markdown report from a workflow run dict."""
    lines = [
        "# AI Agent Workflow Report",
        "",
        f"**Generated:** {datetime.now(timezone.utc).isoformat()}",
        f"**Objective:** {workflow['objective']}",
        f"**Template:** {workflow.get('template_id', 'sales_anomaly')}",
        f"**Mode:** {workflow.get('llm_provider', 'demo')}",
        f"**Status:** {workflow['status']}",
        "",
        "---",
        "",
        "## Agent Findings",
        "",
    ]
    for finding in workflow.get("agent_findings", []):
        lines.append(f"- **{finding['agent_role']}**: {finding['finding']}")

    lines.extend(["", "## Summary", "", workflow.get("final_summary", "")])

    lines.extend(["", "## Recommended Actions", ""])
    for idx, action in enumerate(workflow.get("recommended_next_actions", []), 1):
        lines.append(f"{idx}. {action}")

    lines.extend(["", "## Chart Data", "", "```json"])
    lines.append(json.dumps(workflow.get("chart_data", {}), indent=2))
    lines.extend(["```"])

    lines.extend(["", "## Explainability", ""])
    for step in workflow.get("steps", []):
        explanation = step.get("explanation", {})
        lines.append(f"### {step.get('agent_role', 'Agent')}")
        lines.append("")
        lines.append(f"| Field | Value |")
        lines.append(f"|-------|-------|")
        lines.append(f"| **Input Used** | {_fmt(explanation.get('input_used'))} |")
        lines.append(f"| **Decision** | {_fmt(explanation.get('decision'))} |")
        lines.append(f"| **Confidence** | {_fmt(explanation.get('confidence'))} |")
        lines.append(f"| **Why** | {_fmt(explanation.get('why'))} |")
        lines.append("")

    lines.extend(["## Workflow Trace", ""])
    for step in workflow.get("steps", []):
        lines.extend(
            [
                f"### {step['name']}",
                "",
                f"- **Agent:** {step.get('agent_role', 'Agent')}",
                f"- **Status:** {step['status']}",
                f"- **Tool:** `{step['tool_name']}`",
                "",
                "```json",
                json.dumps(step.get("result"), indent=2),
                "```",
                "",
            ]
        )
    return "\n".join(lines)


def _fmt(value) -> str:
    """Format a value for table display."""
    if value is None:
        return "--"
    if isinstance(value, dict):
        return json.dumps(value)
    return str(value)
