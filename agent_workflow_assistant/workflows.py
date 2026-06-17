"""Workflow engine — executes plans using dynamic state wiring."""

from __future__ import annotations

import logging
from datetime import datetime, timezone
from uuid import uuid4

from agent_workflow_assistant.llm import LLMClient, build_llm_client
from agent_workflow_assistant.models import AgentFinding, StepStatus, WorkflowRequest, WorkflowRun
from agent_workflow_assistant.planner import create_plan
from agent_workflow_assistant.tools import TOOL_REGISTRY

logger = logging.getLogger(__name__)


def run_workflow(
    objective: str,
    context: dict | None = None,
    llm_provider: str = "demo",
    llm_client: LLMClient | None = None,
) -> WorkflowRun:
    """Execute a full workflow and return the completed run."""

    run_id = f"run-{uuid4().hex[:10]}"
    created_at = datetime.now(timezone.utc).isoformat()
    request = WorkflowRequest(objective=objective, context=context or {})
    plan = create_plan(request)

    # Shared state is the inter-step communication bus.
    shared_state: dict = {}

    for step in plan.steps:
        step.status = StepStatus.RUNNING
        tool = TOOL_REGISTRY.get(step.tool_name)
        if tool is None:
            step.result = {"error": f"Unknown tool: {step.tool_name}"}
            step.status = StepStatus.FAILED
            break

        # Build tool_input: start with the step's own input, then overlay
        # values pulled from shared state via inputs_from_state.
        tool_input = dict(step.tool_input)
        for input_key, state_key in step.inputs_from_state.items():
            if state_key in shared_state:
                tool_input[input_key] = shared_state[state_key]

        try:
            step.result = tool(tool_input)
            step.explanation = _build_step_explanation(step)
            step.status = StepStatus.COMPLETED
        except Exception as exc:
            logger.exception("Step %s failed", step.name)
            step.result = {"error": str(exc)}
            step.explanation = {
                "decision": "Step failed before completion.",
                "confidence": "low",
                "why": str(exc),
            }
            step.status = StepStatus.FAILED
            break

        # Push results into shared state via outputs_to_state.
        if step.result:
            for result_key, state_key in step.outputs_to_state.items():
                if result_key in step.result:
                    shared_state[state_key] = step.result[result_key]

    status = (
        StepStatus.COMPLETED
        if all(s.status == StepStatus.COMPLETED for s in plan.steps)
        else StepStatus.FAILED
    )
    evidence = _build_evidence(shared_state)
    client = llm_client or build_llm_client(llm_provider)

    return WorkflowRun(
        run_id=run_id,
        created_at=created_at,
        objective=objective,
        template_id=plan.template_id,
        llm_provider=llm_provider,
        status=status,
        steps=plan.steps,
        agent_findings=_build_agent_findings(plan.steps),
        chart_data=_build_chart_data(shared_state),
        final_summary=client.summarize(objective, evidence),
        recommended_next_actions=shared_state.get("actions", []),
    )


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _build_evidence(shared_state: dict) -> list[str]:
    """Construct human-readable evidence strings from shared state."""
    evidence: list[str] = []
    if shared_state.get("event_count"):
        evidence.append(f"processed {shared_state['event_count']} events")
    if shared_state.get("total_revenue"):
        evidence.append(f"total revenue was {shared_state['total_revenue']}")
    if shared_state.get("top_channel"):
        evidence.append(f"top channel was {shared_state['top_channel']}")
    if shared_state.get("anomaly_count") is not None:
        evidence.append(f"detected {shared_state['anomaly_count']} anomalies")
    if shared_state.get("risk_level"):
        evidence.append(f"risk level assessed as {shared_state['risk_level']}")
    return evidence


def _build_agent_findings(steps: list) -> list[AgentFinding]:
    """Extract one-line findings from each completed step."""
    findings: list[AgentFinding] = []
    for step in steps:
        if not step.result or step.status != StepStatus.COMPLETED:
            continue
        result = step.result
        # Try to produce a meaningful summary from whatever keys are present.
        if "event_count" in result and "source_path" in result:
            finding = f"Loaded {result.get('event_count', 0)} records for analysis."
        elif "total_revenue" in result and "anomaly_count" in result:
            finding = (
                f"Profiled {result.get('event_count', 0)} events — "
                f"revenue {result.get('total_revenue', 0)}, "
                f"{result.get('anomaly_count', 0)} anomalies detected."
            )
        elif "risk_level" in result:
            finding = (
                f"Rated risk as {result.get('risk_level', 'unknown')} "
                f"({result.get('anomaly_rate_percent', 0)}% anomaly rate)."
            )
        elif "actions" in result:
            finding = f"Prepared {len(result.get('actions', []))} recommended actions."
        else:
            finding = f"Completed step with {len(result)} output fields."
        findings.append(AgentFinding(agent_role=step.agent_role, finding=finding))
    return findings


def _build_step_explanation(step) -> dict:
    """Build an explainability dict for a completed step."""
    result = step.result or {}

    if "source_path" in result:
        return {
            "input_used": result.get("source_path"),
            "decision": f"Loaded {result.get('event_count', 0)} records for downstream analysis.",
            "confidence": "high" if result.get("event_count", 0) else "low",
            "why": "The workflow needs structured evidence before other agents can reason over it.",
        }
    if "detected_columns" in result:
        return {
            "input_used": result.get("detected_columns", {}),
            "decision": f"Detected {result.get('anomaly_count', 0)} anomalies across {result.get('event_count', 0)} records.",
            "confidence": "medium" if result.get("detected_columns", {}).get("amount") else "low",
            "why": "Column detection maps uploaded data into revenue, channel, category, and anomaly signals.",
        }
    if "risk_level" in result:
        return {
            "input_used": f"{result.get('anomaly_rate_percent', 0)}% anomaly rate",
            "decision": f"Assigned {result.get('risk_level', 'unknown')} risk.",
            "confidence": "high",
            "why": result.get("review_note", "Risk is derived from anomaly concentration."),
        }
    if "actions" in result:
        return {
            "input_used": f"{len(result.get('actions', []))} recommended actions",
            "decision": "Prepared stakeholder-ready next steps.",
            "confidence": "high",
            "why": "Actions combine operational summary needs, review guardrails, and data sufficiency.",
        }
    return {
        "input_used": "step result",
        "decision": "Step completed.",
        "confidence": "medium",
        "why": "No specialized explanation template matched this step.",
    }


def _build_chart_data(shared_state: dict) -> dict:
    """Build visualization-ready chart data from shared state."""
    event_count = int(shared_state.get("event_count", 0) or 0)
    anomaly_count = int(shared_state.get("anomaly_count", 0) or 0)
    return {
        "channels": shared_state.get("channel_breakdown", {}),
        "categories": shared_state.get("category_breakdown", {}),
        "risk": {
            "level": shared_state.get("risk_level", "unknown"),
            "anomaly_rate_percent": shared_state.get("anomaly_rate_percent", 0),
        },
        "quality": {
            "normal_events": max(event_count - anomaly_count, 0),
            "anomaly_events": anomaly_count,
        },
    }
