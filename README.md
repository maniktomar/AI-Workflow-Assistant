<div align="center">

<img src="https://upload.wikimedia.org/wikipedia/commons/1/10/Fastapi-logo.png" height="50" alt="FastAPI Logo" /> &nbsp; &nbsp; &nbsp;
<img src="https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg" height="50" alt="React Logo" />

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=28&pause=1000&color=10B981&center=true&vCenter=true&width=700&lines=AI+Agent+Workflow+Assistant;Dynamic+Multi-Agent+Orchestration;Automated+Operational+Insights;Built+with+FastAPI+%26+Vanilla+JS)](https://git.io/typing-svg)

**A dynamic orchestration engine that uses specialized AI agents to analyze operational data, assess risks, and recommend actionable business next steps.**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

</div>

---

## 🚀 Why This Platform?

Many AI projects are hardcoded to solve just one problem. This platform was built as a **flexible, template-driven orchestration engine**. By defining dynamic state blueprints, you can feed it any structured evidence (sales logs, incident reports, support tickets) and the agent network will automatically adjust its reasoning to fit the domain.

---

## ✨ Interactive Features

| 🧠 Agentic Orchestration | 🔌 Dynamic Engine | 📊 Dashboard & API |
|:---|:---|:---|
| 🤖 Network of specialized agents | ⚡ No hardcoded if/else logic | 🌐 FastAPI backend endpoints |
| 🛡️ Guardrails and confidence scoring | 🧩 Declarative state wiring blueprints | 🖥️ Clean Vanilla JS/CSS frontend |
| 📋 Automatic operational next steps | 🔍 Auto-detects data schema columns | ⬇️ JSON, Markdown, and PDF exports |

### 📦 Pre-Configured Templates
1. 🛒 **Sales Anomaly Investigation** (`sales_anomaly`)
2. 🚨 **Incident Response Orchestration** (`incident_response`)
3. 🎫 **Customer Support Escalation** (`customer_support`)
4. 📊 **Project Portfolio Review** (`project_review`)

---

## 🏗️ System Architecture

```mermaid
graph TD;
    subgraph Client
        UI[🖥️ Web Dashboard]
        CLI[💻 CLI Interface]
    end

    subgraph FastAPI Backend
        API[⚡ API Router]
        ENG[⚙️ Workflow Engine]
        PLAN[🗺️ Dynamic Planner]
    end

    subgraph AI Layer
        STATE[(Shared State Context)]
        AGENT1[🕵️ Data Analyst]
        AGENT2[⚖️ Risk Reviewer]
        AGENT3[💡 Action Recommender]
    end

    UI -->|REST Request| API
    CLI -->|Execute| ENG
    API --> ENG
    ENG -->|Reads Template| PLAN
    PLAN -->|Creates Plan| STATE
    
    STATE -->|Extract Inputs| AGENT1
    AGENT1 -->|Push Outputs| STATE
    
    STATE -->|Extract Inputs| AGENT2
    AGENT2 -->|Push Outputs| STATE
    
    STATE -->|Extract Inputs| AGENT3
    AGENT3 -->|Push Outputs| STATE
    
    STATE -->|Final Results| API
```

---

## 🛠️ Quick Start Guide

<details>
<summary><b>1. Installation</b></summary>

Clone the repository and install the dependencies. It's highly recommended to use a virtual environment.

```bash
git clone https://github.com/maniktomar/AI-Workflow-Assistant.git
cd AI-Workflow-Assistant
python -m venv .venv

# Activate (Windows)
.\.venv\Scripts\Activate.ps1
# Activate (Mac/Linux)
source .venv/bin/activate

pip install -r requirements.txt
```
</details>

<details>
<summary><b>2. Configuration (Demo vs OpenAI)</b></summary>

By default, the assistant runs in **Demo Mode**, which uses local logic to simulate agent behaviour without requiring an API key. 

If you want to use the full LLM engine, set your OpenAI API key in your terminal before running:
```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY="sk-your-key-here"

# Mac/Linux
export OPENAI_API_KEY="sk-your-key-here"
```
</details>

<details>
<summary><b>3. Running the Web UI</b></summary>

To launch the backend API and serve the interactive dashboard:

```bash
python -m agent_workflow_assistant.server
```
Then open your browser and navigate to **[http://localhost:8000](http://localhost:8000)**.
</details>

<details>
<summary><b>4. Running via CLI</b></summary>

You can also run workflows head-less directly from the terminal. The repository includes sample datasets for all templates in the `data/` folder.

```bash
# Run the Incident Response template with sample data
python -m agent_workflow_assistant.cli \
  --template incident_response \
  --data-path data/sample_incident_events.jsonl \
  --limit 10
```
</details>

---

## 🤝 Contributing & Customization

The engine uses a dynamic blueprint pattern. You can create completely new AI workflows without writing backend code. Instead of hard-coding steps, you just define a new template in `templates.py`:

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

<div align="center">
  <i>Built by Manik Tomar</i>
</div>
