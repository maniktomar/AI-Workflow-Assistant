# 🤖 AI Agent Workflow Assistant

> A dynamic, multi-agent orchestration engine that automatically analyzes operational data, assesses risk, and recommends business next steps.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

The **AI Agent Workflow Assistant** is a lightweight, template-driven orchestration platform. It uses a network of specialized AI agents to process structured evidence (like sales records or incident logs) and turn them into actionable business intelligence.

## ✨ Features

- **🧠 Multi-Agent Orchestration:** Specialized agents (e.g., Data Analyst, Risk Reviewer, Action Recommender) work in sequence, passing state intelligently between steps.
- **🔌 Dynamic State Wiring:** No hardcoded logic! Workflows are defined declaratively via templates mapping `inputs_from_state` and `outputs_to_state`.
- **📊 Generic Profiling Tools:** Auto-detects data schema to work seamlessly with different domains (revenue, SLA breaches, severity, etc.) out-of-the-box.
- **🌐 FastAPI Backend & Web UI:** Includes a beautiful web interface to upload data, view agent reasoning in real-time, and download execution reports.
- **💻 CLI Support:** Run head-less workflow analyses directly from the terminal.

## 📦 Included Templates

The platform comes pre-configured with four powerful operational templates, alongside sample datasets:

1. 🛒 **Sales Anomaly Investigation** (`sales_anomaly`)
2. 🚨 **Incident Response Orchestration** (`incident_response`)
3. 🎫 **Customer Support Escalation** (`customer_support`)
4. 📊 **Project Portfolio Review** (`project_review`)

---

## 🚀 Getting Started

### 1. Installation

Clone the repository and install the dependencies. It's recommended to use a virtual environment.

```bash
git clone https://github.com/maniktomar/AI-Workflow-Assistant.git
cd AI-Workflow-Assistant
pip install -r requirements.txt
```

### 2. Configuration (Optional)

By default, the assistant runs in **Demo Mode**, which uses local logic to simulate agent behaviour without requiring an API key. 

If you want to use the full LLM engine, set your OpenAI API key:
```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY="sk-your-key-here"

# Mac/Linux
export OPENAI_API_KEY="sk-your-key-here"
```

### 3. Running the Web UI

To launch the beautiful, interactive dashboard:

```bash
python -m agent_workflow_assistant.server
```
Then open your browser and navigate to **[http://localhost:8000](http://localhost:8000)**.

### 4. Running via CLI

You can also run workflows entirely from the command line:

```bash
# Run the Incident Response template with sample data
python -m agent_workflow_assistant.cli \
  --template incident_response \
  --data-path data/sample_incident_events.jsonl \
  --limit 10
```

---

## 🏗️ Architecture

The engine uses a dynamic blueprint pattern. Instead of hard-coding steps, you define a template in `templates.py`:

```python
WorkflowStep(
    name="Profile sales events",
    agent_role="Data Analyst Agent",
    tool_name="profile_events",
    inputs_from_state={"events": "events"},
    outputs_to_state={
        "anomaly_count": "anomaly_count",
        "total_revenue": "total_revenue"
    }
)
```
The `WorkflowEngine` then dynamically parses this blueprint and routes data between tools via a `shared_state` dictionary.

---

## 🤝 Contributing

Contributions are welcome! If you want to add a new workflow template, simply:
1. Add your new template blueprint to `templates.py`
2. Add a sample dataset in the `data/` folder
3. Submit a pull request!
