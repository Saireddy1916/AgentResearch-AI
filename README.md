<div align="center">

# AgentResearch AI

### Multi-Agent Research & Intelligence Platform

An intelligent research platform powered by LangGraph, Azure OpenAI and live web search that transforms complex research questions into structured, evidence-based intelligence reports.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-OpenAI-0078D4?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-10B981?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-MVP-38BDF8?style=for-the-badge)

</div>

---

## Project Overview

AgentResearch AI is an Agentic AI research application that combines Large Language Models, external web search tools and coordinated research agents to automate information discovery, analysis and report generation.

The platform implements a sequential multi-agent workflow using LangGraph, enabling specialized agents to collaborate through shared state management.

Users can conduct general research, explore technology trends, perform market analysis and discover relevant AI engineering job opportunities through a professional enterprise dashboard.

---

## Business Problem

Traditional research requires significant manual effort across multiple websites, search engines and information sources.

Common challenges include:

- Time-consuming information discovery.
- Duplicate and irrelevant search results.
- Unstructured research data.
- Difficulty identifying key findings.
- Manual preparation of research reports.
- Limited visibility into research sources.

AgentResearch AI addresses these challenges through automated research planning, information retrieval, evidence analysis and structured report generation.

---

## Key Features

| Feature | Description |
|---------|-------------|
| Multi-Agent Architecture | Four specialized research stages |
| Research Planning | AI-generated search strategies |
| Live Web Search | External information retrieval using DDGS |
| Source Deduplication | Removes duplicate source URLs |
| Research Analysis | Extracts key findings from retrieved evidence |
| Report Generation | Creates structured Markdown research reports |
| Job Intelligence | Discovers relevant AI engineering opportunities |
| Live Progress Tracking | Displays agent execution status |
| Source Library | Searchable collection of retrieved sources |
| Interactive Analytics | Source distribution and research statistics |
| Research History | Session-based research management |
| Data Export | Markdown, JSON and CSV downloads |
| Enterprise Dashboard | Responsive dark-themed interface |

---

## System Architecture

```mermaid
flowchart TD

    A[User Research Request] --> B[Streamlit Dashboard]

    B --> C[LangGraph StateGraph]

    C --> D[Research Planning Agent]

    D --> E[Structured Research Plan]

    E --> F[Web Research Agent]

    F --> G[DDGS Search Tool]

    G --> H[Source Collection]

    H --> I[URL Deduplication]

    I --> J[Research Analysis Agent]

    J --> K[Report Generation Agent]

    K --> L[Research Intelligence Report]

    L --> M[Interactive Dashboard]

    M --> N[Source Analytics]

    M --> O[Research History]

    M --> P[Markdown JSON CSV Export]
```

---

## Multi-Agent Architecture

### 1. Research Planning Agent

Responsibilities:

- Understand user research objectives.
- Generate targeted web search queries.
- Consider requested research periods.
- Produce structured research plans.
- Validate planning outputs using Pydantic.

### 2. Web Research Agent

Responsibilities:

- Execute generated search queries.
- Retrieve relevant web search results.
- Collect titles, URLs and descriptions.
- Remove duplicate source URLs.
- Assign unique source identifiers.

### 3. Research Analysis Agent

Responsibilities:

- Analyze collected research evidence.
- Identify important findings.
- Recognize conflicting information.
- Highlight evidence limitations.
- Preserve source references.

### 4. Report Generation Agent

Responsibilities:

- Transform analysis into professional reports.
- Generate executive summaries.
- Organize research findings.
- Provide recommendations.
- Include source references.
- Identify research limitations.

---

## Agent Execution Workflow

```mermaid
sequenceDiagram

    participant U as User
    participant UI as Streamlit
    participant P as Planning Agent
    participant W as Web Research Agent
    participant S as Search Tool
    participant A as Analysis Agent
    participant R as Report Agent

    U->>UI: Submit Research Topic
    UI->>P: Initialize LangGraph Workflow

    P->>P: Generate Research Plan
    P->>W: Transfer Search Queries

    W->>S: Execute Web Searches
    S-->>W: Return Search Results

    W->>A: Transfer Deduplicated Sources

    A->>A: Analyze Research Evidence

    A->>R: Transfer Research Findings

    R->>R: Generate Structured Report

    R-->>UI: Return Final Research State

    UI-->>U: Display Report and Analytics
```

---

## Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python 3.11 |
| Agent Orchestration | LangGraph |
| Large Language Models | Azure OpenAI |
| Artificial Intelligence | Generative AI, Agentic AI |
| Web Search | DDGS |
| Structured Validation | Pydantic |
| Frontend | Streamlit |
| UI Design | HTML, CSS |
| Data Processing | Pandas |
| Visualization | Plotly |
| Configuration | Python-Dotenv |
| Dependency Management | UV |
| Version Control | Git, GitHub |
| Development Environment | Visual Studio Code |

---

## Application Modules

### Workspace Overview

- Research session statistics.
- Total retrieved sources.
- Generated search queries.
- Multi-agent architecture overview.
- Latest research report.

### Research Studio

Supports research categories such as:

- Artificial Intelligence
- Technology
- Market Research
- Business Intelligence
- Career Research
- Education
- General Research

Includes configurable research depth and search periods.

### Job Intelligence

A dedicated research module for discovering opportunities related to:

- Agentic AI Engineer
- Generative AI Engineer
- AI Automation Engineer
- RAG Developer
- AI Engineer
- LLM Engineer
- AI Agent Developer
- Azure AI Developer

Search preferences include location, experience, salary expectations, work mode and posting period.

Job listings require independent verification before application.

### Research Analytics

- Source distribution by domain.
- Retrieved source counts.
- Search query statistics.
- Interactive research tables.
- Source filtering and original source links.

### Research History

- Session-based report history.
- Previous research findings.
- Report downloads.
- History management.

---

## Application Screenshots

<!-- Add actual application screenshots here.

![Dashboard](assets/dashboard.png)

![Research Studio](assets/research-studio.png)

![Job Intelligence](assets/job-intelligence.png)

![Research Report](assets/research-report.png)

![Source Analytics](assets/analytics.png)

-->

---

## Project Structure

```text
AgentResearch-AI/
|
|-- .streamlit/
|   |-- config.toml
|
|-- app.py
|-- agents.py
|-- tools.py
|-- workflow.py
|-- prompts.py
|
|-- .env.example
|-- .gitignore
|-- .python-version
|-- pyproject.toml
|-- uv.lock
|-- README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.11
- UV package manager
- Git
- Azure OpenAI resource
- Compatible Azure OpenAI model deployment
- Internet connection

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AgentResearch-AI.git

cd AgentResearch-AI
```

### Install Dependencies

```bash
uv sync
```

### Configure Environment Variables

Create a local `.env` file.

```powershell
Copy-Item .env.example .env
```

Add your Azure OpenAI credentials.

```env
AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE.openai.azure.com/
AZURE_OPENAI_API_KEY=YOUR_API_KEY
AZURE_OPENAI_DEPLOYMENT=YOUR_DEPLOYMENT_NAME
```

Never upload actual API credentials to GitHub.

---

## Running the Application

### Test Azure OpenAI

```bash
uv run python agents.py
```

### Test Web Search

```bash
uv run python tools.py
```

### Test LangGraph Workflow

```bash
uv run python workflow.py
```

### Launch Streamlit Dashboard

```bash
uv run streamlit run app.py --server.port 8506
```

Open the application at:

```text
http://localhost:8506
```

---

## AI Engineering Concepts

| Engineering Domain | Implementation |
|--------------------|----------------|
| Agentic AI | Specialized research agents |
| Agent Orchestration | LangGraph StateGraph |
| State Management | TypedDict shared research state |
| Workflow Engineering | Nodes and directed edges |
| LLM Integration | Azure OpenAI v1 API |
| Prompt Engineering | Role-specific system prompts |
| Tool Integration | External web search |
| Information Retrieval | Search query generation |
| Structured Outputs | JSON and Pydantic validation |
| Data Processing | Source collection and deduplication |
| Data Visualization | Interactive Plotly analytics |
| Software Engineering | Modular Python architecture |
| AI Security | Environment-based credential management |

---

## Security and Privacy

The application implements:

- Environment variable-based credential management.
- Git exclusion rules for sensitive files.
- User consent before external AI processing.
- Structured research plan validation.
- Instructions against fabricated information.
- Instructions to treat retrieved search content as untrusted data.
- Restrictions on displayed source URL schemes.

Research queries and collected information are processed through external AI and search services.

Prompt-based safeguards do not guarantee protection against every prompt injection or inaccurate AI response.

---

## Current Limitations

- Research uses search snippets rather than full webpage extraction.
- Search providers may impose rate limits.
- AI-generated findings require independent verification.
- Job posting dates and application status are not independently confirmed.
- Research history is session-based.
- Azure OpenAI usage may incur charges.
- Current agent orchestration follows a predefined sequential workflow.
- Authentication and persistent storage are not implemented.

---

## Future Roadmap

### Phase 1: Research Intelligence

- [x] Azure OpenAI integration
- [x] Research Planning Agent
- [x] Web Research Agent
- [x] Research Analysis Agent
- [x] Report Generation Agent
- [x] LangGraph orchestration
- [x] Interactive dashboard
- [x] Job Intelligence module
- [x] Report exports

### Phase 2: Advanced Agentic AI

- [ ] Conditional agent routing
- [ ] Research verification agent
- [ ] Self-correcting research loops
- [ ] Autonomous query refinement
- [ ] Full webpage extraction
- [ ] RAG integration
- [ ] MCP tool integration
- [ ] Citation validation

### Phase 3: Production Engineering

- [ ] FastAPI backend
- [ ] PostgreSQL database
- [ ] User authentication
- [ ] Docker containerization
- [ ] Automated testing
- [ ] GitHub Actions CI/CD
- [ ] Azure cloud deployment
- [ ] LLMOps monitoring
- [ ] Scheduled research automation

---

## Potential Use Cases

- Technology research
- AI job discovery
- Market intelligence
- Competitive research
- Academic research assistance
- Business intelligence
- Industry trend analysis
- Automated research documentation

---

## Developer

<div align="center">

### Sai Reddy

**Aspiring Agentic AI Engineer | Generative AI Developer | AI Automation Engineer**

Building intelligent applications using AI agents, Large Language Models, RAG systems, automation and cloud technologies.

</div>

---

<div align="center">

**AgentResearch AI — Intelligence Beyond Search**

Built with Python, LangGraph and Azure OpenAI.

</div>