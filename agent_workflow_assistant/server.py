"""FastAPI server for the AI Agent Workflow Assistant.

Run with:
    python -m agent_workflow_assistant.server

or:
    uvicorn agent_workflow_assistant.server:app --reload --port 8000
"""

from __future__ import annotations

import base64
import logging
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from agent_workflow_assistant.reports import build_markdown_report
from agent_workflow_assistant.storage import build_dashboard, save_run
from agent_workflow_assistant.templates import list_templates
from agent_workflow_assistant.workflows import run_workflow

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
UPLOADS_DIR = PROJECT_ROOT / "data" / "uploads"
WEB_DIR = Path(__file__).resolve().parent / "web"

app = FastAPI(title="AI Agent Workflow Assistant", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Request/Response models
# ---------------------------------------------------------------------------

class WorkflowRunRequest(BaseModel):
    objective: str = "Analyze sales workflow data and recommend operational next steps"
    data_path: str = "data/sample_sales_events.jsonl"
    limit: int = 25
    template_id: str = "sales_anomaly"
    llm_provider: str = "demo"


class UploadRequest(BaseModel):
    filename: str
    content: str
    encoding: str = "text"


class ReportRequest(BaseModel):
    workflow: dict[str, Any]


# ---------------------------------------------------------------------------
# API routes
# ---------------------------------------------------------------------------

@app.get("/api/templates")
def api_templates():
    return list_templates()


@app.post("/api/workflows/run")
def api_run_workflow(request: WorkflowRunRequest):
    try:
        result = run_workflow(
            objective=request.objective,
            context={
                "data_path": request.data_path,
                "limit": request.limit,
                "template_id": request.template_id,
            },
            llm_provider=request.llm_provider,
        )
        run_data = result.model_dump(mode="json")
        save_run(run_data)
        return run_data
    except Exception as exc:
        logger.exception("Workflow failed")
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/api/dashboard")
def api_dashboard():
    return build_dashboard()


@app.post("/api/uploads/events")
def api_upload(request: UploadRequest):
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    dest = UPLOADS_DIR / request.filename
    if request.encoding == "base64":
        dest.write_bytes(base64.b64decode(request.content))
    else:
        dest.write_text(request.content, encoding="utf-8")
    return {"data_path": str(dest)}


@app.post("/api/reports/markdown", response_class=PlainTextResponse)
def api_markdown_report(request: ReportRequest):
    return build_markdown_report(request.workflow)


# ---------------------------------------------------------------------------
# Static files (serve the web UI)
# ---------------------------------------------------------------------------

if WEB_DIR.is_dir():
    app.mount("/static", StaticFiles(directory=str(WEB_DIR)), name="static")

    from fastapi.responses import FileResponse

    @app.get("/")
    def serve_index():
        return FileResponse(str(WEB_DIR / "index.html"))


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("agent_workflow_assistant.server:app", host="0.0.0.0", port=8000, reload=False)
