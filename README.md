# 🤖 AutoGen & Groq Multi-Agent Research System

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/framework-Microsoft%20AutoGen-orange.svg)](https://github.com/microsoft/autogen)
[![LLM Engine](https://img.shields.io/badge/LLM-Groq%20LLaMA--3.3--70B-green.svg)](https://groq.com/)

An autonomous, multi-agent research workflow built with **Microsoft AutoGen** and **Groq LLaMA 3.3 70B**. The system utilizes a **Hierarchical Supervisor Pattern** to orchestrate specialized AI agents that perform automated topic research, data synthesis, custom tool execution, and local file persistence.

---

## 🌟 Key Features

- **Hierarchical Agent Supervision**: Implements a centralized supervisor node (`GroupChatManager`) that controls agent turn-taking and conversation workflow.
- **Ultra-Fast LLM Inference**: Powered by Groq's high-speed inference engine using `llama-3.3-70b-versatile`.
- **Function Calling & Tool Execution**: 
  - `web_search_tool`: Simulates intelligent web information retrieval.
  - `save_final_note`: Formats and persists compiled reports into local files.
- **Autonomous Termination**: Clean execution lifecycle controlled by agent state signals (`TERMINATE`).

---

## 🏗️ Architecture & Workflow

```mermaid
sequenceDiagram
    autonumber
    participant Admin as UserProxy (Admin)
    participant Manager as Supervisor (ChatManager)
    participant Researcher as Researcher Agent
    participant Executor as Executor Agent
    participant Disk as File Storage

    Admin->>Manager: Initiate Research Task
    Manager->>Researcher: Route task to Researcher
    Researcher->>Admin: Call web_search_tool(topic)
    Admin-->>Researcher: Return search findings
    Researcher-->>Manager: Provide concise research bullet points
    Manager->>Executor: Route research to Executor
    Executor->>Admin: Call save_final_note(content)
    Admin->>Disk: Persist report to research_notepad.txt
    Executor-->>Manager: Return TERMINATE signal
    Manager-->>Admin: Workflow complete
```

---

## 👥 Multi-Agent Roles

| Agent Name | Type | Primary Responsibilities |
| :--- | :--- | :--- |
| **Admin (`UserProxyAgent`)** | Tool Executor | Executes registered Python tools locally without manual intervention. |
| **Supervisor (`GroupChatManager`)** | Orchestrator | Evaluates chat context and selects the next agent based on execution goals. |
| **Researcher (`AssistantAgent`)** | Information Collector | Uses search tools to collect factual bullet points on requested topics. |
| **Executor (`AssistantAgent`)** | Content Synthesizer | Compiles findings into a structured report and triggers report storage. |

---

## 📁 Project Structure

```text
├── autogen_multi_agent.py    # Main multi-agent workflow & tool definitions
├── output1.PNG               # Execution screenshot: Researcher agent response
├── output2.PNG               # Execution screenshot: Executor report synthesis
├── output3.PNG               # Execution screenshot: Workflow termination
├── requirements.txt          # Project dependencies
└── README.md                 # Technical documentation
```

---

## 🚀 Quickstart Guide

### Prerequisites

- Python 3.10 or higher
- A Groq API Key (Get one from [Groq Console](https://console.groq.com/))

### 1. Installation

Clone the repository and install required Python packages:

```bash
git clone https://github.com/YOUR_USERNAME/autogen-groq-multiagent-researcher.git
cd autogen-groq-multiagent-researcher
pip install -r requirements.txt
```

### 2. Environment Setup

Set your Groq API key in your environment terminal:

**Linux / macOS:**
```bash
export GROQ_API_KEY="your_groq_api_key_here"
```

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your_groq_api_key_here"
```

**Windows (CMD):**
```cmd
set GROQ_API_KEY=your_groq_api_key_here
```

### 3. Running the System

Execute the multi-agent workflow script:

```bash
python autogen_multi_agent.py
```

---

## 📸 Execution Screenshots

### 1. Researcher Agent Gathering Information
![Researcher Step](output1.PNG)

### 2. Executor Agent Synthesizing Report
![Executor Step](output2.PNG)

### 3. Workflow Completion & Termination
![Termination Step](output3.PNG)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
