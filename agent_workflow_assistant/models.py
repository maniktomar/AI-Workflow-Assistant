"""Pydantic models for the AI Agent Workflow Assistant."""

from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class StepStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


class WorkflowRequest(BaseModel):
    objective: str = Field(..., min_length=5)
    context: dict[str, Any] = Field(default_factory=dict)


class WorkflowStep(BaseModel):
    """A single step in a workflow plan.

    ``inputs_from_state`` maps *tool_input keys* → *shared-state keys* so the
    engine can inject data from previous steps automatically.  For example::

        inputs_from_state={"events": "events"}

    means "take shared_state['events'] and pass it as tool_input['events']".

    ``outputs_to_state`` maps *result keys* → *shared-state keys* so the engine
    can store results for downstream steps.  For example::

        outputs_to_state={"events": "events"}

    means "take result['events'] and store it as shared_state['events']".
    """

    name: str
    agent_role: str
    tool_name: str
    tool_input: dict[str, Any] = Field(default_factory=dict)
    inputs_from_state: dict[str, str] = Field(default_factory=dict)
    outputs_to_state: dict[str, str] = Field(default_factory=dict)
    status: StepStatus = StepStatus.PENDING
    result: dict[str, Any] | None = None
    explanation: dict[str, Any] = Field(default_factory=dict)


class AgentFinding(BaseModel):
    agent_role: str
    finding: str


class WorkflowPlan(BaseModel):
    objective: str
    template_id: str = "sales_anomaly"
    steps: list[WorkflowStep]


class WorkflowRun(BaseModel):
    run_id: str
    created_at: str
    objective: str
    template_id: str = "sales_anomaly"
    llm_provider: str = "demo"
    status: StepStatus
    steps: list[WorkflowStep]
    agent_findings: list[AgentFinding] = Field(default_factory=list)
    chart_data: dict[str, Any] = Field(default_factory=dict)
    final_summary: str
    recommended_next_actions: list[str] = Field(default_factory=list)
