from __future__ import annotations

import argparse
import json

from agent_workflow_assistant.templates import list_templates
from agent_workflow_assistant.workflows import run_workflow


def main() -> None:
    available_templates = [t["id"] for t in list_templates()]

    parser = argparse.ArgumentParser(
        description="Run the AI Agent Workflow Assistant.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="Available templates: " + ", ".join(available_templates),
    )
    parser.add_argument(
        "--objective",
        default="Analyze sales workflow data and recommend operational next steps",
        help="High-level goal for the workflow run.",
    )
    parser.add_argument(
        "--data-path",
        default="data/sample_sales_events.jsonl",
        help="Path to the evidence data file (JSONL, CSV, JSON, or PDF).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=25,
        help="Maximum number of events to load.",
    )
    parser.add_argument(
        "--template",
        choices=available_templates,
        default="sales_anomaly",
        help="Workflow template to use.",
    )
    parser.add_argument(
        "--llm-provider",
        choices=["demo", "openai"],
        default="demo",
        help="LLM provider for summarisation.",
    )
    args = parser.parse_args()

    run = run_workflow(
        objective=args.objective,
        context={
            "data_path": args.data_path,
            "limit": args.limit,
            "template_id": args.template,
        },
        llm_provider=args.llm_provider,
    )
    print(json.dumps(run.model_dump(mode="json"), indent=2))


if __name__ == "__main__":
    main()
