"""Workflow templates for the AI Agent Workflow Assistant.

Each template defines a reusable workflow pattern with pre-configured steps,
agent roles, tool mappings, and state wiring.  The planner uses templates to
build dynamic execution plans.
"""

from __future__ import annotations

from typing import Any


# ---------------------------------------------------------------------------
# Step blueprints shared across templates
# ---------------------------------------------------------------------------

def _load_step(*, name: str = "Load evidence data", role: str = "Planner Agent") -> dict[str, Any]:
    """Step blueprint: load events from file."""
    return {
        "name": name,
        "agent_role": role,
        "tool_name": "load_events",
        "inputs_from_state": {},
        "outputs_to_state": {"events": "events"},
    }


def _profile_step(*, name: str = "Profile event data", role: str = "Data Analyst Agent") -> dict[str, Any]:
    """Step blueprint: profile/analyze events."""
    return {
        "name": name,
        "agent_role": role,
        "tool_name": "profile_events",
        "inputs_from_state": {"events": "events"},
        "outputs_to_state": {
            "event_count": "event_count",
            "total_revenue": "total_revenue",
            "top_channel": "top_channel",
            "anomaly_count": "anomaly_count",
            "channel_breakdown": "channel_breakdown",
            "category_breakdown": "category_breakdown",
        },
    }


def _risk_step(*, name: str = "Review risk signals", role: str = "Risk Reviewer Agent") -> dict[str, Any]:
    """Step blueprint: assess risk from profile data."""
    return {
        "name": name,
        "agent_role": role,
        "tool_name": "review_risk_signals",
        "inputs_from_state": {
            "anomaly_count": "anomaly_count",
            "event_count": "event_count",
        },
        "outputs_to_state": {
            "risk_level": "risk_level",
            "anomaly_rate_percent": "anomaly_rate_percent",
            "review_note": "review_note",
        },
    }


def _recommend_step(*, name: str = "Recommend next actions", role: str = "Action Recommender Agent") -> dict[str, Any]:
    """Step blueprint: produce recommended actions."""
    return {
        "name": name,
        "agent_role": role,
        "tool_name": "recommend_actions",
        "inputs_from_state": {
            "anomaly_count": "anomaly_count",
            "event_count": "event_count",
            "risk_level": "risk_level",
        },
        "outputs_to_state": {"actions": "actions"},
    }


# ---------------------------------------------------------------------------
# Template definitions
# ---------------------------------------------------------------------------

WORKFLOW_TEMPLATES: dict[str, dict[str, Any]] = {
    "sales_anomaly": {
        "name": "Sales Anomaly Investigation",
        "objective": "Analyze sales workflow data and recommend operational next steps",
        "description": "Profiles sales events, anomaly indicators, and business next actions.",
        "default_data": "data/sample_sales_events.jsonl",
        "steps": [
            _load_step(name="Load sales evidence"),
            _profile_step(name="Profile sales events"),
            _risk_step(name="Assess revenue risk signals"),
            _recommend_step(name="Recommend sales operations actions"),
        ],
    },
    "incident_response": {
        "name": "Incident Response Workflow",
        "objective": "Triage operational incident evidence and recommend escalation actions",
        "description": "Uses the agent chain to frame incidents, risk severity, and response owners.",
        "default_data": "data/sample_incident_events.jsonl",
        "steps": [
            _load_step(name="Load incident reports", role="Incident Coordinator Agent"),
            _profile_step(name="Classify incident severity", role="Incident Analyst Agent"),
            _risk_step(name="Assess escalation risk", role="Escalation Review Agent"),
            _recommend_step(name="Recommend response actions", role="Response Planner Agent"),
        ],
    },
    "customer_support": {
        "name": "Customer Support Triage",
        "objective": "Analyze customer support signals and recommend resolution priorities",
        "description": "Demonstrates how the workflow can adapt to service operations.",
        "default_data": "data/sample_support_tickets.jsonl",
        "steps": [
            _load_step(name="Load support tickets", role="Support Intake Agent"),
            _profile_step(name="Analyze ticket patterns", role="Support Analyst Agent"),
            _risk_step(name="Assess SLA breach risk", role="SLA Review Agent"),
            _recommend_step(name="Prioritize resolution actions", role="Resolution Planner Agent"),
        ],
    },
    "project_review": {
        "name": "Resume Project Review",
        "objective": "Review project evidence and recommend improvements for an interview demo",
        "description": "Positions the assistant as a portfolio and product-readiness reviewer.",
        "default_data": "data/sample_project_metrics.jsonl",
        "steps": [
            _load_step(name="Load project evidence", role="Portfolio Scanner Agent"),
            _profile_step(name="Evaluate project health", role="Project Analyst Agent"),
            _risk_step(name="Identify project risks", role="Risk Assessment Agent"),
            _recommend_step(name="Recommend project improvements", role="Improvement Advisor Agent"),
        ],
    },
}


# ---------------------------------------------------------------------------
# Public helpers
# ---------------------------------------------------------------------------

def get_template(template_id: str) -> dict[str, Any]:
    """Return a template by id, falling back to ``sales_anomaly``."""
    return WORKFLOW_TEMPLATES.get(template_id, WORKFLOW_TEMPLATES["sales_anomaly"])


def list_templates() -> list[dict[str, str]]:
    """Return a list of all templates with their metadata (excluding step details)."""
    return [
        {
            "id": template_id,
            "name": template["name"],
            "objective": template["objective"],
            "description": template["description"],
        }
        for template_id, template in WORKFLOW_TEMPLATES.items()
    ]
