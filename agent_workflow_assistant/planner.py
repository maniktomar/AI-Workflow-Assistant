"""Workflow planner — builds dynamic execution plans from templates."""

from __future__ import annotations

from agent_workflow_assistant.models import WorkflowPlan, WorkflowRequest, WorkflowStep
from agent_workflow_assistant.templates import get_template


def create_plan(request: WorkflowRequest) -> WorkflowPlan:
    """Create a ``WorkflowPlan`` from a user request.

    The planner reads the selected template, injects runtime context
    (data path, limit) into the first step's ``tool_input``, and converts
    each template step blueprint into a fully-typed ``WorkflowStep``.
    """
    data_path = request.context.get("data_path", "data/sample_sales_events.jsonl")
    limit = request.context.get("limit", 25)
    template_id = request.context.get("template_id", "sales_anomaly")
    template = get_template(template_id)

    steps: list[WorkflowStep] = []
    for idx, step_blueprint in enumerate(template["steps"]):
        tool_input: dict = {}
        # The first step (data loader) receives the runtime data path & limit.
        if idx == 0:
            tool_input = {"path": data_path, "limit": limit}

        steps.append(
            WorkflowStep(
                name=step_blueprint["name"],
                agent_role=step_blueprint["agent_role"],
                tool_name=step_blueprint["tool_name"],
                tool_input=tool_input,
                inputs_from_state=step_blueprint.get("inputs_from_state", {}),
                outputs_to_state=step_blueprint.get("outputs_to_state", {}),
            )
        )

    return WorkflowPlan(
        objective=request.objective,
        template_id=template_id,
        steps=steps,
    )
